import csv
from pathlib import Path
r=list(csv.DictReader((Path(__file__).parent/'zones.csv').open()))
assert len({x['id'] for x in r})==48
for x in r: assert 0<=int(x['subscribed'])<=int(x['available'])<=int(x['households'])
for d in ['All','North','Central','East','South']:
 z=[x for x in r if d=='All' or x['district']==d]; s=lambda k:sum(int(x[k]) for x in z); h=s('households'); print(d,h,round(s('available')/h*100,2),round(s('subscribed')/h*100,2),round((s('available')-s('subscribed'))/h*100,2))
print('Five-year PV',3200000+sum(420000/1.04**y for y in range(1,6)))
