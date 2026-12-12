"""Fetch OECD Corporate Tax Statistics statutory corporate income tax rates and write data/*.csv.
Run: python3 scripts/build.py   (standard library and curl; OECD's API refuses some clients, so we use curl with retries)"""
import csv, io, statistics, subprocess, time
from collections import defaultdict

URL = ("https://sdmx.oecd.org/public/rest/data/OECD.CTP.TPS,DSD_TAX_CIT@DF_CIT,2.0/all"
       "?dimensionAtObservation=AllDimensions")
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"

for attempt in range(8):
    p = subprocess.run(["curl", "-sSf", "-A", UA, "-H", "Accept: application/vnd.sdmx.data+csv; charset=utf-8", URL],
                       capture_output=True, text=True)
    if p.returncode == 0 and p.stdout.startswith("DATAFLOW"):
        break
    time.sleep(15 * (attempt + 1))
else:
    raise SystemExit(f"OECD fetch failed: {p.stderr}")
with open("archive/oecd-cit.csv", "w", encoding="utf-8") as f:
    f.write(p.stdout)

names = {r["iso3"]: r["name"] for r in csv.DictReader(open("archive/jurisdiction-names.csv", encoding="utf-8"))}
rates = defaultdict(dict)
for r in csv.DictReader(io.StringIO(p.stdout)):
    if r["TARGETING"] != "ST" or not r["OBS_VALUE"]:
        continue  # keep standard rates; TA = reduced rates targeted at small business
    key = (int(r["TIME_PERIOD"]), r["REF_AREA"])
    if r["MEASURE"] == "CIT_C":
        rates[key]["combined"] = float(r["OBS_VALUE"])
    elif r["MEASURE"] == "CIT" and r["SECTOR"] == "S1311":
        rates[key]["central"] = float(r["OBS_VALUE"])

missing = sorted({c for _, c in rates} - set(names))
if missing:
    raise SystemExit(f"add names for {missing} to archive/jurisdiction-names.csv")
fmt = lambda v: "" if v is None else f"{v:.2f}".rstrip("0").rstrip(".")
with open("data/rates.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "iso3", "jurisdiction", "combined_rate_pct", "central_government_rate_pct"])
    for (y, c) in sorted(rates, key=lambda k: (k[0], names[k[1]])):
        v = rates[(y, c)]
        if "combined" in v:
            w.writerow([y, c, names[c], fmt(v["combined"]), fmt(v.get("central"))])

# The OECD file records 0% for some jurisdictions in early years and a positive rate later. For some
# that is real (Andorra had no corporate tax until 2012); for others (Benin, Togo) it means the rate
# was not collected. Averages therefore use a consistent panel: jurisdictions with a rate in every year
# from 2000 that never move from 0% to a positive rate. Years where a panel member is missing are left out.
series = defaultdict(dict)
for (y, c), v in rates.items():
    if "combined" in v:
        series[c][y] = v["combined"]
years = sorted({y for y, _ in rates})
switchers = {c for c, v in series.items() if any(v[y] == 0 and any(v[z] > 0 for z in v if z > y) for y in v)}
panel = [c for c, v in series.items() if c not in switchers and 2000 in v]
with open("data/summary.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "jurisdictions", "mean_rate_pct", "median_rate_pct", "zero_rate_jurisdictions", "below_15_pct_jurisdictions"])
    for y in years:
        if any(y not in series[c] for c in panel):
            continue
        v = [series[c][y] for c in panel]
        w.writerow([y, len(v), f"{statistics.mean(v):.1f}", f"{statistics.median(v):.1f}", sum(x == 0 for x in v), sum(x < 15 for x in v)])
print(sum("combined" in v for v in rates.values()), "jurisdiction-years; panel", len(panel), "; left out of averages:", sorted(names[c] for c in switchers))
