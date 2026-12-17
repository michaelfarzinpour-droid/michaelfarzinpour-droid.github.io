"""Compare R's independently calculated measures with Python's published summary."""
import csv,json
from pathlib import Path
d=Path(__file__).resolve().parents[1]/'data'
r={x['metric']:float(x['value']) for x in csv.DictReader((d/'r_replication_summary.csv').open())}
p=json.loads((d/'computed_summary.json').read_text())
mapping={'complete':'complete','late':'late','baseline_finish':'baseline_finish','forecast_finish':'forecast_finish','critical_count':'critical_count','planned_cost':'planned_cost','spent':'spent','active_high_risk':'high_risk','coding_agreement':'agreement','cohen_kappa':'kappa'}
for k,v in mapping.items():
    assert (round(r[k],4) if k=='cohen_kappa' else r[k])==p[v],(k,r[k],p[v])
    print(k,r[k],p[v],'MATCH')
print('PASS: all ten independent R/Python summary metrics agree (kappa at four decimal places).')
