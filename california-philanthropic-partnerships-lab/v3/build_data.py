import csv,random,json
from pathlib import Path
p=Path(__file__).parent
random.seed(46)
regions=['Los Angeles','Bay Area','Central San Joaquin','Inland SoCal','North State','Southern Border']
rows=[]
for i in range(240):
 r=regions[i%6]; burden=random.randint(20,99); access=random.randint(15,90); readiness=random.randint(20,95)
 rows.append(dict(id=f'C{i+1:03}',region=r,burden=burden,access_gap=access,readiness=readiness,households=random.randint(80,900),priority=round(.45*burden+.35*access+.2*readiness,1)))
with (p/'synthetic_communities.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(p/'data.js').write_text('const communities='+json.dumps(rows)+';')
