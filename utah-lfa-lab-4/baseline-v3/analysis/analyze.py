"""Deterministic fictional service-application case. No Utah agency records."""
import csv, json, random, statistics as st, pathlib, math
ROOT=pathlib.Path(__file__).resolve().parents[1]; D=ROOT/'data'; D.mkdir(exist_ok=True)
rng=random.Random(3382); rows=[]
sites=['North','Central','East','South']
for week in range(1,25):
 for si,site in enumerate(sites):
  for k in range(100):
   pilot=si<2; post=week>=13; treated=pilot and post
   complex_=rng.random()<.28; channel=rng.choice(['Digital','Assisted','Mail'])
   incomplete=rng.random() < (.16 if treated else .32)+.07*complex_+.05*(channel=='Mail')
   rework=rng.random()<(.10 if treated else .19)+.32*incomplete+.07*complex_
   touch=round(max(12,rng.gauss(40+18*complex_+23*rework-5*treated,8)),1)
   queue=round(max(0,rng.gauss(8+4*complex_+5*incomplete+2*rework-3.5*treated+.08*(week-1)+.4*si,3)),2)
   review=round(max(.25,rng.gauss(2.7+2.3*complex_+2.2*rework-.6*treated,1.3)),2)
   cycle=round(queue+review+touch/480,2)
   accurate=int(rng.random() < .985-.012*rework-.012*complex_)
   resolved=int(cycle<=15 and accurate)
   response=rng.random()<(.59 if channel=='Digital' else .44)
   sat=int(rng.random()<max(.15,min(.96,.90-.018*cycle-.10*rework))) if response else ''
   rows.append(dict(case_id=f'F{len(rows)+1:05}',week=week,site=site,group='Pilot' if pilot else 'Comparison',period='Post' if post else 'Baseline',channel=channel,complex_case=int(complex_),incomplete=int(incomplete),rework=int(rework),touch_minutes=touch,queue_days=queue,review_days=review,cycle_days=cycle,accurate=accurate,resolved_15d=resolved,survey_response=int(response),satisfied=sat))
with (D/'synthetic_cases.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def metrics(rr):
 n=len(rr); ss=[x['satisfied'] for x in rr if x['survey_response']];
 return dict(n=n,median=round(st.median(x['cycle_days'] for x in rr),3),mean=round(st.mean(x['cycle_days'] for x in rr),3),p90=round(sorted(x['cycle_days'] for x in rr)[math.ceil(n*.9)-1],3),queue=round(st.mean(x['queue_days'] for x in rr),3),review=round(st.mean(x['review_days'] for x in rr),3),touch=round(st.mean(x['touch_minutes'] for x in rr),3),rework=round(st.mean(x['rework'] for x in rr),5),incomplete=round(st.mean(x['incomplete'] for x in rr),5),accuracy=round(st.mean(x['accurate'] for x in rr),5),resolved=round(st.mean(x['resolved_15d'] for x in rr),5),response=round(len(ss)/n,5),satisfaction=round(st.mean(ss),5) if ss else None,survey_n=len(ss))
groups={g+' '+p:metrics([x for x in rows if x['group']==g and x['period']==p]) for g in ['Pilot','Comparison'] for p in ['Baseline','Post']}
weekly=[dict(week=w,group=g,**metrics([x for x in rows if x['week']==w and x['group']==g])) for w in range(1,25) for g in ['Pilot','Comparison']]
segments=[dict(channel=c,**metrics([x for x in rows if x['channel']==c and x['group']=='Pilot' and x['period']=='Post'])) for c in ['Digital','Assisted','Mail']]
complexity=[dict(complex_case=c,**metrics([x for x in rows if x['complex_case']==c and x['group']=='Pilot' and x['period']=='Post'])) for c in [0,1]]
did={m:round(groups['Pilot Post'][m]-groups['Pilot Baseline'][m]-(groups['Comparison Post'][m]-groups['Comparison Baseline'][m]),5) for m in ['mean','touch','rework','resolved','accuracy']}
# Scenario planning: capacity released is not a budget saving unless realization is separately assumed.
volume=20800; rate=42; recurring=45000; setup=95000; reduction=max(0,-did['touch']); fiscal=[]
for name,adopt,realize in [('Low',.60,0),('Base',.80,.25),('High',1,.60)]:
 hours=volume*adopt*reduction/60; capacity=hours*rate; cash=capacity*realize
 fiscal.append(dict(name=name,adoption=adopt,realization=realize,hours=round(hours,2),capacity_value=round(capacity,2),annual_cash=round(cash,2),year1_net_cost=round(setup+recurring-cash,2),ongoing_net_cost=round(recurring-cash,2)))
checks={'row_count':len(rows)==9600,'unique_ids':len({x['case_id'] for x in rows})==len(rows),'24_weeks':len({x['week'] for x in rows})==24,'balanced_sites':all(sum(x['site']==s for x in rows)==2400 for s in sites),'binary_valid':all(x[k] in (0,1) for x in rows for k in ['complex_case','incomplete','rework','accurate','resolved_15d','survey_response']),'cycle_components':all(abs(x['cycle_days']-x['queue_days']-x['review_days']-x['touch_minutes']/480)<.011 for x in rows),'missing_survey_only_nonresponse':all((x['satisfied']=='')==(x['survey_response']==0) for x in rows),'resolved_definition':all(x['resolved_15d']==int(x['cycle_days']<=15 and x['accurate']) for x in rows),'nonnegative_times':all(min(x['touch_minutes'],x['queue_days'],x['review_days'],x['cycle_days'])>=0 for x in rows),'balanced_cells':all(v['n']==2400 for v in groups.values()),'weekly_reconciliation':sum(x['n'] for x in weekly)==len(rows),'cash_not_above_capacity':all(x['annual_cash']<=x['capacity_value'] for x in fiscal)}
assert all(checks.values()),checks
out=dict(groups=groups,weekly=weekly,segments=segments,complexity=complexity,did=did,fiscal=fiscal,assumptions=dict(volume=volume,rate=rate,recurring=recurring,setup=setup,reduction=reduction),checks=checks)
(D/'results.json').write_text(json.dumps(out,indent=2)); (D/'qa.json').write_text(json.dumps(checks,indent=2)); print(json.dumps({'groups':groups,'did':did,'fiscal':fiscal,'checks':checks},indent=2))
