"""Baseline deterministic demonstrations; no real individual observations."""
import csv
from pathlib import Path
root=Path(__file__).resolve().parent
with (root/'public_spending.csv').open() as f:
    rows=list(csv.DictReader(f))
assert len(rows)==4
for r in rows:
    print(r['payer'],float(r['amount_billions_usd']))
sample=.25; target=.45
unweighted=18*sample+4*(1-sample)
weighted=18*target+4*(1-target)
crude=(.35*.65+.12*.35)-(.20*.25+.05*.75)
standardized=(.35*.5+.12*.5)-(.20*.5+.05*.5)
control=[14,13,12]; treated=[18,17,13]
did=(treated[-1]-treated[-2])-(control[-1]-control[-2])
placebo=(treated[1]-treated[0])-(control[1]-control[0])
assert abs(standardized-.11)<1e-10 and did==-3 and placebo==0
print(f'Unweighted {unweighted:.1f}%; weighted {weighted:.1f}%; crude {crude*100:.1f} pp; standardized {standardized*100:.1f} pp; DiD {did} pp')
