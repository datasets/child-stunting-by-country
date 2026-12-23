"""Download UNICEF's child stunting estimates into archive/.
    python3 scripts/fetch.py        (standard library only)

These are the UNICEF, WHO and World Bank joint child malnutrition estimates, from UNICEF's data warehouse. The two
downloads are about 12 MB each, mostly repeated notes and groupings of countries not used here, so only the rows and
columns used are kept:
  stunting-share.csv    NT_ANT_HAZ_NE2_MOD, % of children under five who are stunted
  stunting-number.csv   NT_ANT_HAZ_NE2_MOD_NUMTH, thousands of children under five who are stunted
  sources.json          URLs, date, and size and sha256 of the full downloads and of the files kept
"""
import csv, datetime, hashlib, io, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://sdmx.data.unicef.org/ws/public/sdmxapi/rest/data/UNICEF,NUTRITION,1.0/.{}......?format=csv&labels=both"
FILES = {"stunting-share.csv": "NT_ANT_HAZ_NE2_MOD", "stunting-number.csv": "NT_ANT_HAZ_NE2_MOD_NUMTH"}
KEEP = ["REF_AREA", "Geographic area", "REPORTING_LVL", "INDICATOR", "SEX", "TIME_PERIOD", "OBS_VALUE", "LOWER_BOUND", "UPPER_BOUND",
        "UNIT_MULTIPLIER", "UNIT_MEASURE", "OBS_FOOTNOTE"]
SAME = {"AGE": "_T", "WEALTH_QUINTILE": "_T", "RESIDENCE": "_T", "MATERNAL_EDU_LVL": "_T", "HEAD_OF_HOUSE": "_T"}
GROUPS = ("UNSDG_", "WB_LI", "WB_LMI", "WB_UMI", "WB_HI")  # UN regions and World Bank income groups


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(15 * attempt)


ARCHIVE.mkdir(exist_ok=True)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": []}
for name, code in FILES.items():
    url = API.format(code)
    data = get(url)
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
    missing = set(KEEP + list(SAME)) - set(reader.fieldnames or [])
    if missing:
        raise SystemExit(f"fetch: {code}: columns missing: {sorted(missing)}")
    rows = []
    for r in reader:
        if r["INDICATOR"] != code or any(r[k] != v for k, v in SAME.items()):
            raise SystemExit(f"fetch: {code}: unexpected row: {r}")
        if r["REPORTING_LVL"] == "C" or r["REF_AREA"].startswith(GROUPS):
            rows.append([r[k] for k in KEEP])
    if len(rows) < 14000:
        raise SystemExit(f"fetch: {code}: only {len(rows)} rows")
    rows.sort()
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(KEEP)
    w.writerows(rows)
    kept = out.getvalue().encode()
    (ARCHIVE / name).write_bytes(kept)
    meta["files"].append({"name": name, "url": url, "downloadBytes": len(data), "downloadSha256": hashlib.sha256(data).hexdigest(),
                          "rowsKept": len(rows), "bytes": len(kept), "sha256": hashlib.sha256(kept).hexdigest()})
    print(f"{name}: {len(rows)} rows kept, {len(kept)} bytes, from {len(data)}")
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
