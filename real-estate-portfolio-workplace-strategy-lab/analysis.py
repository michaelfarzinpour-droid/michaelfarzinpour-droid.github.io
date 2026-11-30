"""Run beside the downloaded CSV files. All inputs are synthetic."""
import csv
from pathlib import Path
from collections import Counter
root=Path(__file__).parent
def read(file):
 with open(root/file,newline='') as f:return list(csv.DictReader(f))
p=read('properties.csv');a=read('attendance.csv');m=read('markets.csv')
assert len(p)==12 and len(a)==720 and len(m)==6
assert len({r['id'] for r in p})==len(p)
assert len({(r['property_id'],r['date']) for r in a})==len(a)
assert set(r['market'] for r in p)<={r['id'] for r in m}
assert set(r['property_id'] for r in a)<={r['id'] for r in p}
for r in p:
 vals=[int(x['attendance']) for x in a if x['property_id']==r['id']]
 assert len(vals)==60 and min(vals)>=0 and max(vals)<=int(r['desks'])
 assert max(vals)==int(r['peak'])
 print(r['id'], 'peak utilization',round(max(vals)/int(r['desks'])*100,1))
print('All checks passed.')
