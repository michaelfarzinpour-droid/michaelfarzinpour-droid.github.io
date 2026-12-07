import csv
from pathlib import Path
p=Path(__file__).parent
rows=list(csv.DictReader(open(p/'data/county_evidence.csv')))
vals=[int(r['Median household income 2020-2024 (2024 USD)']) for r in rows]
print('Selected counties:',len(vals),'income range:',min(vals),max(vals),'gap:',max(vals)-min(vals))
assert max(vals)-min(vals)==35393
base=5_000_000; gap=1_800_000*.30
print('Hypothetical funding gap:',gap,'revised:',base-gap)
assert base-gap==4_460_000
