"""Reproduce synthetic records and descriptive metrics; no actual resident data."""
import csv
seed=731
def rng():
    global seed
    seed=(seed*1664525+1013904223)&0xffffffff
    return seed/4294967296
sites=['Cedar Court','Juniper Village','Willow Gardens','Maple Commons']
ages=['Youth','Adult','Senior']
records=[]
for i in range(480):
    s=i%4
    age=ages[int(rng()*3)]
    barrier=rng()<[.28,.4,.55,.35][s]
    visits=int(rng()*8)+1
    completed=rng()<(.57 if barrier else .83)
    assessed=completed and rng()<.79
    passed=assessed and rng()<.74
    records.append(dict(id=f'R{i+1:03}',site=sites[s],age=age,barrier=barrier,visits=visits,completed=completed,assessed=assessed,passed=passed))
def summarize(rows):
    n=len(rows); c=sum(r['completed'] for r in rows); a=sum(r['assessed'] for r in rows); p=sum(r['passed'] for r in rows)
    return dict(n=n,completion=c/n if n else None,coverage=a/c if c else None,observed_pass=p/a if a else None,lower=p/c if c else None,upper=(p+c-a)/c if c else None)
if __name__=='__main__':
    with open('synthetic-residents.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=records[0]);w.writeheader();w.writerows(records)
    for site in ['All']+sites:
        print(site,summarize([r for r in records if site=='All' or r['site']==site]))
