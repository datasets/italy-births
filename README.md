Italy recorded about 356,000 births in 2025 (355,772), the fewest since the country was unified in the 1860s. It was the 17th fall in a row, down from 577,000 in 2008, and fewer births than in 1918, a year of war and influenza (676,000). In 1964, at the height of the baby boom, Italy had three times as many (1.04 million). This dataset gives live births in Italy every year since 1862, at today's borders, from ISTAT, the national statistics office.

## What stands out

- **The peak came in 1920**, with 1.2 million births after the First World War, which had cut them to 676,000 in 1918.
- **The long decline has two phases**: from the mid-1960s to the mid-1990s, when births halved to about 525,000, and since 2008, when they fell by a further 38%.
- **The birth rate has fallen from about 37 per 1,000 people in the 1860s** to about 9 in the late 1990s (the last year of the rate in this dataset).

## Data

- `data/births.csv`: one row per year, 1862 to 2025: live births; for 1862 to 1998, also the resident population on 1 January, deaths and the birth rate per 1,000 residents; and the ISTAT table each year comes from.

All figures are for Italy within its present borders; for earlier years ISTAT reconstructed them from the censuses (its 1965 historical yearbook). To 1951 the historical table gives births and deaths in thousands, so those years are rounded to the nearest thousand; population is in thousands to 1952 and exact from about 1991. The birth rate is per 1,000 of the year's average population. From 1999 the figures are ISTAT's counts of live births to residents; the historical table and the current series agree exactly for 1999 to 2014, the years both cover. ISTAT may revise the latest year.

## Source and licence

ISTAT, [Serie storiche](https://seriestoriche.istat.it/), Tavola 2.3 (resident population, live births, deaths and rates, 1862-2014, at current borders; the file is in `archive/`), and the ISTAT data warehouse, live births (dataflow 25_74_DF_DCIS_NATI2_1). ISTAT content is licensed under [Creative Commons Attribution 4.0](https://www.istat.it/note-legali/) unless otherwise stated. Please credit ISTAT.

## Upkeep

Updated annually. ISTAT adds each year's births about a year later; a GitHub Actions job checks monthly, rebuilds the file with `python3 scripts/build.py` (it needs xlrd), runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for 2025.
