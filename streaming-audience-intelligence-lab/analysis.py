"""Reproduce the descriptive and adjusted retention analyses from exported CSVs."""
import csv, math, sys
from collections import Counter
with open(sys.argv[1] if len(sys.argv)>1 else "synthetic-audience.csv") as f:
    a=list(csv.DictReader(f))
for g in ["All","Family","Drama fans","Sports fans","Explorers"]:
    rows=[x for x in a if g=="All" or x["segment"]==g]
    n=len(rows); k=sum(int(x["renew"]) for x in rows); p=k/n; z=1.96
    den=1+z*z/n; center=(p+z*z/(2*n))/den; half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
    print(g,n,round(p,4),round(center-half,4),round(center+half,4))
X=[[1,float(x["hours"])/10,*[int(x["segment"]==s) for s in ["Family","Drama fans","Sports fans"]],*[int(x["channel"]==c) for c in ["Paid social","Partner"]]] for x in a]
y=[int(x["renew"]) for x in a]; b=[0.0]*7
for _ in range(350):
    g=[0.0]*7
    for x,t in zip(X,y):
        p=1/(1+math.exp(-sum(v*c for v,c in zip(x,b))))
        for j,v in enumerate(x): g[j]+=v*(t-p)
    b=[v+.6*u/len(a) for v,u in zip(b,g)]
print("Coefficients:",b,"Odds ratios:",[math.exp(v) for v in b])
