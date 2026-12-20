"""Public-literature benchmark and scenario analysis. Standard library only.
Run: python public_volume_model.py [output_directory]
Historical estimates are published aggregates, not raw claims. Scenario rates
are judgmental assumptions, not fitted forecasts or confidence bounds.
"""
import csv
from pathlib import Path
import sys

RAI = {2015:10693, 2016:15781, 2017:20476, 2018:30025, 2019:34451, 2020:35825, 2021:39164}
NAM = {2022:43015} # weighted NIS MT hospitalizations; separate method/source
BASE_YEAR, BASE = 2022, NAM[2022]
RATES = {"slow":0.03, "base":0.07, "expansion":0.10}
def cagr(start, end, years): return (end/start)**(1/years)-1
def projection(year, rate): return round(BASE*(1+rate)**(year-BASE_YEAR))
def write_csv(path, headings, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(headings); w.writerows(rows)
def main():
    out=Path(sys.argv[1]) if len(sys.argv)>1 else Path(".")
    out.mkdir(parents=True,exist_ok=True)
    assert round(cagr(RAI[2015], RAI[2021], 6)*100,1)==24.2
    assert round(cagr(RAI[2019], RAI[2021], 2)*100,1)==6.6
    assert all(projection(BASE_YEAR,r)==BASE for r in RATES.values())
    for year in range(2023,2032):
        vals=[projection(year,r) for r in RATES.values()]
        assert vals==sorted(vals) and len(set(vals))==3
    write_csv(out/"public_volume_history.csv", ["year","published_estimate","measure","source_doi"], [(y,n,"estimated procedures","10.1136/jnis-2022-019777") for y,n in RAI.items()]+[(2022,BASE,"weighted MT hospitalizations","10.1161/svi270000_328")])
    write_csv(out/"public_volume_scenarios.csv", ["year","scenario","assumed_annual_growth","projected_mt_hospitalizations","status"], [(y,s,r,projection(y,r),"scenario, not observed") for y in range(2023,2032) for s,r in RATES.items()])
    print("2015–2021 CAGR:",round(cagr(RAI[2015],RAI[2021],6)*100,2))
    print("2019–2021 CAGR:",round(cagr(RAI[2019],RAI[2021],2)*100,2))
    print("2031 scenarios:", {s:projection(2031,r) for s,r in RATES.items()})
if __name__=="__main__": main()
