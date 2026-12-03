"""Reproduce descriptive counts from the saved FY2025 NIH RePORTER snapshot.
Query: title keyword discharge; fiscal_years [2025]; limit 50.
No inference about funding probability, full landscape, or lifetime award totals.
"""
import csv
from collections import Counter
from pathlib import Path
rows=list(csv.DictReader((Path(__file__).parent/'nih-awards.csv').open()))
assert len({r['ID'] for r in rows})==len(rows)
amounts=[float(r['Award amount']) for r in rows if r['Award amount']]
print('Records',len(rows),'Reported FY sum',sum(amounts),'Missing amounts',len(rows)-len(amounts))
for k in ('Admin IC','Mechanism','Institution'):
 print(k, Counter(r[k] for r in rows))
