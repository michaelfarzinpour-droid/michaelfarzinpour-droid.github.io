"""Synthetic Van Westendorp demo; Python 3 standard library only."""
import csv, random, pathlib
P=pathlib.Path(__file__).resolve().parent
def generate():
    rng=random.Random(20261202)
    rows=[]
    for i in range(126):
        g='Value seekers' if i%2==0 else 'Design loyalists'
        c=max(9,round(rng.gauss(20+(g=='Design loyalists')*7,5)))
        b=c+rng.randint(5,13)
        e=b+rng.randint(8,17)
        x=e+rng.randint(7,15)
        if i>=120: b=c-1
        rows.append([i+1,g,c,b,e,x])
    with (P/'synthetic_responses.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','segment','too_cheap','bargain','expensive','too_expensive']);w.writerows(rows)
def load():
    with (P/'synthetic_responses.csv').open() as f:
        rows=list(csv.DictReader(f))
    keys=['too_cheap','bargain','expensive','too_expensive']
    out=[]
    for r in rows:
        a=[int(r[k]) for k in keys]
        if 0<a[0]<a[1]<a[2]<a[3]: out.append((r['segment'],a))
    return rows,out
def curves(rows):
    return [(p,*[100*sum((a[j]>=p if j<2 else a[j]<=p) for _,a in rows)/len(rows) for j in range(4)]) for p in range(0,101)]
def intersect(c,i,j):
    # Original range: too cheap with not cheap, too expensive with not expensive.
    # i and j can be negative to represent inverse curves.
    def v(r,k): return r[k] if k>0 else 100-r[-k]
    for a,b in zip(c,c[1:]):
        da=v(a,i)-v(a,j); db=v(b,i)-v(b,j)
        if da==0:return float(a[0])
        if da*db<0 or db==0:return a[0]+(b[0]-a[0])*da/(da-db)
    raise ValueError('No crossing')
def summary(rows):
    c=curves(rows)
    return [intersect(c,1,-2),intersect(c,1,4),intersect(c,2,3),intersect(c,4,-3)]
if __name__=='__main__':
    if not (P/'synthetic_responses.csv').exists():generate()
    raw,rows=load()
    assert len(raw)==126 and len(rows)==120
    print('Group, n, PMC, OPP, IPP, PME')
    for g in ['All','Value seekers','Design loyalists']:
        sub=[r for r in rows if g=='All' or r[0]==g]
        s=summary(sub); assert s[0]<=min(s[1:3])<=max(s[1:3])<=s[3]
        print(g,len(sub),*[round(v,2) for v in s])
