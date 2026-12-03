"""Deterministic enrichment of the original fictional sessions; run from dist."""
import csv,random,json,collections,math
from pathlib import Path
import numpy as np
r=random.Random(2026)
rows=list(csv.DictReader(open('chapter_sessions.csv')))
players={}; encounters=[]; enriched=[]
for x in rows:
 p=x['player_id']; a=players.setdefault(p,{'assist':r.choice(['Off','On']),'controls':r.choice(['Default','Remapped'])})
 d=int(x['deaths']); c=int(x['completed']); minutes=float(x['minutes']); n=r.randint(0,d)
 for j,dd in enumerate([n,d-n]):
  encounters.append(dict(player_id=p,session_id=x['session_id'],chapter=x['chapter'],checkpoint=['Approach','Final encounter'][j],difficulty=x['difficulty'],platform=x['platform'],deaths=dd,retries=dd,seconds=round(minutes*60*(.4 if j==0 else .6)),completed=1 if j==0 else c,recovery_seconds=round(dd*r.uniform(12,35))))
 dialogue=r.randint(3,7);skip=min(dialogue,round(r.random()*dialogue*(.6 if d>=3 else .25)))
 enriched.append(dict(**x,**a,dialogue_opportunities=dialogue,dialogue_skips=skip,optional_interactions=int(x['explore']),scripted_comprehension=r.randint(1,5)))
def save(name,a):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=a[0]);w.writeheader();w.writerows(a)
save('encounters',encounters);save('narrative_accessibility',enriched)
# Single chapter (one observation per exposed player); logistic IRLS with Wald intervals
a=[x for x in enriched if x['chapter']=='Signal Tower']
X=np.array([[1,x['difficulty']=='Hard',x['difficulty']=='Story',x['experience']=='New',x['platform']=='PC'] for x in a],float);y=np.array([int(x['completed']) for x in a]);b=np.zeros(X.shape[1])
for _ in range(50):
 p=1/(1+np.exp(-X@b));w=np.maximum(p*(1-p),1e-10);H=X.T@(X*w[:,None]);delta=np.linalg.solve(H,X.T@(y-p));b+=delta
 if np.max(abs(delta))<1e-9:break
p=1/(1+np.exp(-X@b));se=np.sqrt(np.diag(np.linalg.inv(X.T@(X*(p*(1-p))[:,None]))))
coeff=[dict(term=k,odds_ratio=round(float(np.exp(v)),3),low=round(float(np.exp(v-1.96*s)),3),high=round(float(np.exp(v+1.96*s)),3)) for k,v,s in zip(['Intercept','Hard vs Standard','Story vs Standard','New vs Returning','PC vs Console'],b,se)]
adjusted=[]
for difficulty in ['Story','Standard','Hard']:
 xx=X.copy();xx[:,1]=difficulty=='Hard';xx[:,2]=difficulty=='Story';adjusted.append(dict(difficulty=difficulty,probability=float(np.mean(1/(1+np.exp(-xx@b))))))
payload=dict(encounters=encounters,enriched=enriched,coeff=coeff,adjusted=adjusted,model_n=len(a))
Path('extended.js').write_text('const EXT='+json.dumps(payload,separators=(',',':'))+';')
Path('model_results.json').write_text(json.dumps(dict(coeff=coeff,adjusted=adjusted,n=len(a)),indent=2))
assert len(encounters)==2*len(rows)
assert sum(int(x['deaths']) for x in rows)==sum(x['deaths'] for x in encounters)
assert sum(int(x['completed']) for x in rows)==sum(x['completed'] for x in encounters if x['checkpoint']=='Final encounter')
print(len(encounters),len(enriched),coeff,adjusted)
