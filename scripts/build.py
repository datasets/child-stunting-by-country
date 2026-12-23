"""Build data/*.csv from UNICEF's child stunting estimates in archive/.
    python3 scripts/build.py        (standard library only)

countries.csv  162 countries and territories by year since 2000: share and number of children under five who are
               stunted, each with its uncertainty range, and the share for boys and girls
regions.csv    the same, without ranges, for the world, UN regions and groups, and World Bank income groups

Stops if codes, units, the list of countries or regions, or the notes on countries change, a year or a value is
missing, a share lies outside its range or outside the boys' and girls' shares, boys and girls don't add up to all
children, the continents don't add up to the world, or history gets shorter.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
COUNTRIES = set("""AFG AGO ALB ARG ARM AUS AZE BDI BEL BEN BFA BGD BGR BHR BIH BLR BLZ BOL BRA BRB BRN BTN BWA CAF CHL CHN CIV CMR COD COG
COL COM CPV CRI CUB CZE DEU DJI DOM DZA ECU EGY ERI EST ETH FIN FJI GAB GBR GEO GHA GIN GMB GNB GNQ GRC GTM GUY HND HTI IDN IND IRL IRN
IRQ JAM JOR JPN KAZ KEN KGZ KHM KIR KOR KWT LAO LBN LBR LBY LCA LKA LSO LTU LVA MAR MDA MDG MDV MEX MHL MKD MLI MLT MMR MNE MNG MOZ MRT
MUS MWI MYS NAM NER NGA NLD NPL NRU OMN PAK PAN PER PHL PNG POL PRK PRT PRY PSE QAT ROU RWA SAU SDN SEN SGP SLB SLE SLV SOM SRB SSD STP
SUR SWZ SYC SYR TCA TCD TGO THA TJK TKM TLS TON TTO TUN TUR TUV TZA UGA UKR URY USA UZB VEN VNM VUT WSM YEM ZAF ZMB ZWE""".split())
# Everyday names where UNICEF uses a formal one
NAMES = {"BOL": "Bolivia", "BRN": "Brunei", "COD": "DR Congo", "COG": "Congo", "CIV": "Ivory Coast", "CPV": "Cape Verde", "IRN": "Iran",
         "KOR": "South Korea", "LAO": "Laos", "MDA": "Moldova", "NLD": "Netherlands", "PRK": "North Korea", "PSE": "Palestine",
         "SYR": "Syria", "TUR": "Turkey", "TZA": "Tanzania", "VEN": "Venezuela", "VNM": "Vietnam"}
WORLD = "UNSDG_REGION_GLOBAL"
CONTINENTS = {"UNSDG_AFRICA": "Africa", "UNSDG_ASIA": "Asia", "UNSDG_EUROPE": "Europe", "UNSDG_LAC": "Latin America and the Caribbean",
              "UNSDG_NORTHERNAMR": "Northern America", "UNSDG_OCEANIA": "Oceania"}
SUBREGIONS = {"UNSDG_AUSTRALIANEWZEALAND": "Australia and New Zealand", "UNSDG_CARIBBEAN": "Caribbean", "UNSDG_CENTRALAMR": "Central America",
              "UNSDG_CENTRALASIA": "Central Asia", "UNSDG_EASTERNAFR": "Eastern Africa", "UNSDG_EASTERNASIA": "Eastern Asia",
              "UNSDG_EASTERNEUROPE": "Eastern Europe", "UNSDG_MELANESIA": "Melanesia", "UNSDG_MICRONESIA": "Micronesia",
              "UNSDG_MIDDLEAFR": "Middle Africa", "UNSDG_NORTHAFR": "Northern Africa", "UNSDG_NORTHERNEUROPE": "Northern Europe",
              "UNSDG_POLYNESIA": "Polynesia", "UNSDG_SOUTHAMR": "South America", "UNSDG_SOUTHASIA": "Southern Asia",
              "UNSDG_SOUTHEASTERNASIA": "South-eastern Asia", "UNSDG_SOUTHERNAFR": "Southern Africa", "UNSDG_SOUTHERNEUROPE": "Southern Europe",
              "UNSDG_WESTERNAFR": "Western Africa", "UNSDG_WESTERNASIA": "Western Asia", "UNSDG_WESTERNEUROPE": "Western Europe"}
GROUPS = {"UNSDG_SUBSAHARANAFRICA": "Sub-Saharan Africa", "UNSDG_LDC": "Least developed countries",
          "UNSDG_LLDC": "Landlocked developing countries", "UNSDG_SIDS": "Small island developing states"}
INCOME = {"WB_LI": "Low income", "WB_LMI": "Lower middle income", "WB_UMI": "Upper middle income", "WB_HI": "High income"}
# UN groupings that overlap the ones above; not used
UNUSED = {"UNSDG_AMERICAS", "UNSDG_CENTRALASIASOUTHERNASIA", "UNSDG_EASTERNASIASOUTHEASTERNASIA", "UNSDG_EUROPENORTHERNAMR",
          "UNSDG_OCEANIAexAUSNZL", "UNSDG_WESTERNASIANORTHERNAFR"}
OLD = "Most recent input data is before 2000, interpret with caution"
FIRST, NEWEST = 2000, 2024  # history must start at FIRST and reach at least NEWEST
SEXES = ("_T", "M", "F")


def stop(msg):
    raise SystemExit(f"build: {msg}")


def load(name, code, unit):
    v, names, notes = {}, {}, {}
    with open(ROOT / "archive" / name, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if (r["INDICATOR"], r["UNIT_MULTIPLIER"], r["UNIT_MEASURE"]) != (code, *unit) or r["SEX"] not in SEXES:
                stop(f"{name}: unexpected indicator, unit or sex: {r}")
            key = (r["REF_AREA"], r["SEX"], int(r["TIME_PERIOD"]))
            if key in v:
                stop(f"{name}: repeated row {key}")
            country = r["REPORTING_LVL"] == "C"
            if country != (r["REF_AREA"] in COUNTRIES):
                stop(f"{name}: new country or changed level: {r['REF_AREA']} {r['Geographic area']}")
            x = [float(r[k]) if r[k] else None for k in ("OBS_VALUE", "LOWER_BOUND", "UPPER_BOUND")]
            if x[0] is None or country and (None in x or not x[1] <= x[0] <= x[2]):
                stop(f"{name}: value missing or outside its range: {key} {x}")
            v[key], names[r["REF_AREA"]] = x, r["Geographic area"]
            if country:
                if r["OBS_FOOTNOTE"] not in ("", OLD):
                    stop(f"{name}: new note on {key}: {r['OBS_FOOTNOTE']}")
                notes[r["REF_AREA"]] = r["OBS_FOOTNOTE"]
    areas = COUNTRIES | {WORLD} | CONTINENTS.keys() | SUBREGIONS.keys() | GROUPS.keys() | INCOME.keys() | UNUSED
    if set(names) != areas:
        stop(f"{name}: areas changed: {sorted(set(names) ^ areas)}")
    years = sorted({k[2] for k in v})
    if years != list(range(FIRST, years[-1] + 1)) or years[-1] < NEWEST:
        stop(f"{name}: years missing: {years}")
    if len(v) != len(areas) * len(years) * len(SEXES):
        stop(f"{name}: {len(v)} rows, expected {len(areas) * len(years) * len(SEXES)}")
    return v, names, notes, years


share, names, notes, years = load("stunting-share.csv", "NT_ANT_HAZ_NE2_MOD", ("0", "PCNT"))
number, names2, notes2, years2 = load("stunting-number.csv", "NT_ANT_HAZ_NE2_MOD_NUMTH", ("3", "NUMBER_1000"))
if years != years2 or notes != notes2:
    stop("the two files cover different years or carry different notes")
for (a, s, y), x in share.items():
    m, f = share[a, "M", y][0], share[a, "F", y][0]
    if not 0 < x[0] < 100 or not min(m, f) - 0.01 <= share[a, "_T", y][0] <= max(m, f) + 0.01:
        stop(f"impossible share, or total outside boys and girls: {a} {y}")
    n = number[a, "_T", y][0]
    if abs(number[a, "M", y][0] + number[a, "F", y][0] - n) > max(0.03 * n, 0.1):
        stop(f"boys and girls don't add up to all children: {a} {y}")
for y in years:
    w = number[WORLD, "_T", y][0]
    if abs(sum(number[c, "_T", y][0] for c in CONTINENTS) / w - 1) > 0.005:
        stop(f"continents don't add up to the world in {y}")

p1 = lambda x: f"{x:.1f}"
countries = []
for a in sorted(COUNTRIES, key=lambda a: NAMES.get(a, names[a])):
    for y in years:
        s, n = share[a, "_T", y], number[a, "_T", y]
        countries.append([NAMES.get(a, names[a]), a, y, *map(p1, s), *map(p1, n), p1(share[a, "M", y][0]), p1(share[a, "F", y][0]),
                          "surveys before 2000 only" if notes[a] else ""])
regions = []
for kind, group in (("world", {WORLD: "World"}), ("continent", CONTINENTS), ("subregion", SUBREGIONS), ("country group", GROUPS), ("income group", INCOME)):
    for a, name in group.items():
        for y in years:
            regions.append([name, kind, y, p1(share[a, "_T", y][0]), p1(number[a, "_T", y][0]), p1(share[a, "M", y][0]), p1(share[a, "F", y][0])])


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


write("countries.csv", ["country", "iso3", "year", "stunted_pct", "stunted_pct_low", "stunted_pct_high", "stunted_thousands",
                        "stunted_thousands_low", "stunted_thousands_high", "boys_stunted_pct", "girls_stunted_pct", "note"], countries)
write("regions.csv", ["region", "type", "year", "stunted_pct", "stunted_thousands", "boys_stunted_pct", "girls_stunted_pct"], regions)
print(f"World {years[-1]}: {p1(share[WORLD, '_T', years[-1]][0])}%, {number[WORLD, '_T', years[-1]][0] / 1000:.1f} million")
