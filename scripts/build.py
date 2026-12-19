"""Build live births in Italy every year since 1862, at current borders, from ISTAT.

1862-1998: ISTAT Serie storiche, Tavola 2.3 (population, live births, deaths and rates, 1862-2014, current borders),
           archive/istat-serie-storiche-tavola-2.3.xls (births and deaths in thousands to 1951, exact from 1952).
1999 on:   ISTAT data warehouse, dataflow 25_74_DF_DCIS_NATI2_1 (live births of residents), SDMX-CSV, Italy total.
The two agree exactly for 1999-2014, the years both cover.
Writes data/births.csv. Needs xlrd. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

import xlrd

ROOT = Path(__file__).resolve().parent.parent
SDMX = "https://esploradati.istat.it/SDMXWS/rest/data/25_74_DF_DCIS_NATI2_1/all?startPeriod=1999"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
TOTAL = dict(RESIDENCE_TERR="IT", DATA_TYPE="LBIRTH", CITIZENSHIP_MOTHER="TOTAL", MOTHER_AGE="TOTAL", FATHERS_AGE="TOTAL",
             YEAR_BIRTH_MOTHER="ALL", MARITAL_STATUS_MOTHER="99", MARITAL_STATUS_FATHER="99", PARENTS_CITIZENSHIP="ALL",
             GEOG_AREA_BIRTH="ALL", CITIZEN_FOREIN_OFBIRTH="WORLD", LIVE_BIRTHS_WITHIN_MARRIGE="ALL")


def historical():
    book = xlrd.open_workbook(ROOT / "archive" / "istat-serie-storiche-tavola-2.3.xls")
    out = {}
    for sheet in book.sheets():
        head = next(sheet.row_values(i) for i in range(12) if "Nati vivi" in [str(c).strip() for c in sheet.row_values(i)])
        assert [str(head[j]).strip()[:9] for j in (4, 5)] == ["Nati vivi", "Morti"] and str(head[9]).startswith("Tasso di natalit"), (sheet.name, head)
        for i in range(sheet.nrows):
            y = sheet.cell_value(i, 0)
            if isinstance(y, str) and y.strip().isdigit():  # 1901 is stored as text
                y = float(y.strip())
            if isinstance(y, float) and 1861 < y < 2015:
                pop, births, deaths, rate = (sheet.cell_value(i, j) for j in (3, 4, 5, 9))
                out[int(y)] = (round(births * 1000), round(pop * 1000), round(deaths * 1000), round(rate, 2))
    assert min(out) == 1862 and max(out) == 2014 and len(out) == 153, (min(out), max(out), len(out))
    return out


def recent():
    req = urllib.request.Request(SDMX, headers={"User-Agent": UA, "Accept": "application/vnd.sdmx.data+csv;version=1.0.0"})
    rows = csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=120).read().decode("utf-8-sig")))
    out = {}
    for r in rows:
        if all(r.get(k) == v for k, v in TOTAL.items()):
            y = int(r["TIME_PERIOD"])
            assert y not in out, y
            out[y] = int(float(r["OBS_VALUE"]))
    assert min(out) == 1999 and len(out) >= 27, (min(out), len(out))
    return out


def main():
    h, r = historical(), recent()
    for y in range(1999, 2015):
        assert h[y][0] == r[y], (y, h[y][0], r[y])  # the two sources agree where they overlap
    rows = [[y, h[y][0], h[y][1], h[y][2], h[y][3], "ISTAT Serie storiche, Tavola 2.3"] for y in range(1862, 1999)]
    rows += [[y, r[y], "", "", "", "ISTAT data warehouse, live births"] for y in sorted(r)]
    with open(ROOT / "data" / "births.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "live_births", "population_start_of_year", "deaths", "birth_rate_per_1000", "source"])
        w.writerows(rows)
    print(f"{len(rows)} years, 1862-{rows[-1][0]}; {rows[-1][0]}: {rows[-1][1]:,} births")


if __name__ == "__main__":
    main()
