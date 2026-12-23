Almost one in four children under five is stunted, or too short for their age: 150 million children in 2024. In 2000 it was one in three. This dataset has the share and number of stunted children in 162 countries every year since 2000.

Stunting is what poor food and repeated illness do to a growing child. It [holds children back](https://www.who.int/news-room/fact-sheets/detail/malnutrition) in mind as well as body, the World Health Organization says.

Updated quarterly, when there is something new (see Upkeep). The newest year is 2024.

## What stands out

- **India has gone from half to a third.** An estimated 50% of its young children were stunted in 2000 and 33% in 2024. It still has 37 million stunted children, a quarter of the world's total.
- **Bangladesh fell further, from 55% to 25%.** China, starting much lower, went from 20% to under 5%.
- **Burundi is worst off, at 55%.** It has had the highest rate every year since 2000. In 2000, half or more of young children were stunted in 15 countries. Now, on UNICEF's central estimates, Burundi is the only one.
- **Asia has 61 million fewer stunted children than in 2000, but Africa has 9 million more.** The share fell in Africa too, from 41% to 30%, but the number of children grew faster.
- **Progress has stalled.** The world figure was 22.4% in 2020 and 2021 and 23.2% in 2024. That rise is within the margin of error.
- **Boys are more often stunted than girls** in every country and every year. Worldwide it is 24% of boys and 22% of girls.

## Data

- `data/countries.csv`: share and number of stunted children by country and year, each with a low and high estimate, and the share for boys and girls. Start here.
- `data/regions.csv`: the same for the world, continents, smaller regions and income groups, without the low and high estimates. Only the six continents add up to the world; the `type` column marks them.

A child counts as stunted if they are more than two standard deviations shorter than the middle height for their age in the WHO's growth standards. Even among well-fed children about 2% are that short.

## Caveats

- **These are estimates, not counts.** Most countries measure children only every few years. A statistical model fills the gaps up to 2024.
- **Some recent figures are projections.** Angola's shows a jump from 31% in 2010 to 48% in 2024, but the newest survey UNICEF lists there, from 2015–16, found 38%. The range for 2024 is 39% to 56%. Bahrain and Mauritius have had no survey since 2000, as the `note` column says.
- **Not every country is here.** France, Canada, Spain, Italy and Sweden, among others, have no published estimate.
- **World totals differ slightly from the official report.** UNICEF's database gives 150.0 million for 2024, the [2025 report](https://www.who.int/data/gho/data/themes/topics/joint-child-malnutrition-estimates-unicef-who-wb) 150.2 million.

## Source and licence

Source: the joint child malnutrition estimates of UNICEF, the World Health Organization and the World Bank, 2025 edition, from [UNICEF's data warehouse](https://sdmx.data.unicef.org/) (indicators NT_ANT_HAZ_NE2_MOD and NT_ANT_HAZ_NE2_MOD_NUMTH), downloaded on 23 December 2026. The rows used are in [`archive/`](https://github.com/datasets/child-stunting-by-country/tree/main/archive).

Licence: CC BY 3.0 IGO. UNICEF lists both series on the Humanitarian Data Exchange, for [the share](https://data.humdata.org/dataset/unicef-nt-ant-haz-ne2-mod) and [the number](https://data.humdata.org/dataset/unicef-nt-ant-haz-ne2-mod-numth), with the licence "CC BY 3.0 IGO". The [2025 joint report](https://iris.who.int/handle/10665/381846) itself is under a stricter licence, CC BY-NC-SA 3.0 IGO; this copy uses only UNICEF's data release. DataHub rounded the figures and shortened some country names; UNICEF, WHO and the World Bank do not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/child-stunting-by-country/blob/main/.github/workflows/update.yml) checks UNICEF's database every two or three months. New estimates come out every two years, the next in 2027, and can change the whole history. The build stops if countries, codes or units change, or a value is missing. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
