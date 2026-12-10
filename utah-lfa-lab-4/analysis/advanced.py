"""Version 4 extension: reproducible descriptive diagnostics. Python standard library."""
import csv,json,statistics as st, math,pathlib
P=pathlib.Path(__file__).resolve().parents[1]; D=P/'data'
with (P/'baseline-v3/data/synthetic_cases.csv').open() as f: rows=list(csv.DictReader(f))
for r in rows:
 for k in ['week','complex_case','incomplete','rework','accurate','resolved_15d','survey_response']:r[k]=int(r[k])
 for k in ['touch_minutes','queue_days','review_days','cycle_days']:r[k]=float(r[k])
base=json.loads((P/'baseline-v3/data/results.json').read_text()); group=lambda g,a,b:[r for r in rows if r['group']==g and a<=r['week']<=b]
def avg(rr,k):return st.mean(r[k] for r in rr)
def did(k,a,b,c,d,subset=lambda r:True):
 return (avg(list(filter(subset,group('Pilot',c,d))),k)-avg(list(filter(subset,group('Pilot',a,b))),k))-(avg(list(filter(subset,group('Comparison',c,d))),k)-avg(list(filter(subset,group('Comparison',a,b))),k))
vsm=[]
for g in ['Pilot','Comparison']:
 for p,a,b in [('Baseline',1,12),('Post',13,24)]:
  rr=group(g,a,b); q=avg(rr,'queue_days'); rev=avg(rr,'review_days'); touch=avg(rr,'touch_minutes')/480; total=avg(rr,'cycle_days'); vsm.append([g,p,q,rev,touch,total,q/total,touch/total])
rr=group('Pilot',1,12); defects=[]
# Mutually exclusive classification of rework cases using observed flags, not causal root causes.
for label,test in [('Incomplete intake',lambda r:r['incomplete']==1),('Complete, complex',lambda r:r['incomplete']==0 and r['complex_case']==1),('Complete, routine',lambda r:r['incomplete']==0 and r['complex_case']==0)]: defects.append([label,sum(r['rework'] and test(r) for r in rr)])
defects.sort(key=lambda x:-x[1]); total=sum(x[1] for x in defects); cum=0
for x in defects: cum+=x[1]; x.extend([x[1]/total,cum/total])
pbar=avg(rr,'rework'); control=[]; n=200; l=max(0,pbar-3*math.sqrt(pbar*(1-pbar)/n)); u=min(1,pbar+3*math.sqrt(pbar*(1-pbar)/n))
for w in range(1,25):
 a=group('Pilot',w,w); rate=avg(a,'rework'); control.append([w,len(a),sum(r['rework'] for r in a),rate,pbar,l,u,'Below' if rate<l else 'Above' if rate>u else 'Within'])
# Difference in weekly group means pre-intervention; slope descriptive only.
x=list(range(1,13)); y=[avg(group('Pilot',w,w),'cycle_days')-avg(group('Comparison',w,w),'cycle_days') for w in x]; slope=sum((a-st.mean(x))*(b-st.mean(y)) for a,b in zip(x,y))/sum((a-st.mean(x))**2 for a in x)
sens=[['Full 12 vs 12',did('cycle_days',1,12,13,24)],['Placebo week 7 (pre only)',did('cycle_days',1,6,7,12)],['Exclude weeks 12–14',did('cycle_days',1,11,15,24)],['Routine cases',did('cycle_days',1,12,13,24,lambda r:r['complex_case']==0)],['Complex cases',did('cycle_days',1,12,13,24,lambda r:r['complex_case']==1)]]
for c in ['Digital','Assisted','Mail']:sens.append([c,did('cycle_days',1,12,13,24,lambda r:r['channel']==c)])
# Fiscal extension: constant real dollars, no growth or discount, 80/20 hypothetical GF/state restricted split.
A=base['assumptions']; fiscal=[]
for s,adopt,realize in [('Low',.6,0),('Base',.8,.25),('High',1,.6)]:
 cumulative=0
 for year in range(1,6):
  hours=A['volume']*adopt*A['reduction']/60; cap=hours*A['rate']; cash=cap*realize; cost=(A['setup'] if year==1 else 0)+A['recurring']; net=cost-cash;cumulative+=net
  fiscal.append([s,year,hours,cap,cash,cost,net,net*.8,net*.2,cumulative])
cap=A['volume']*.8*A['reduction']/60*A['rate']; thresholds={'ongoing':A['recurring']/cap,'five_year':(A['setup']/5+A['recurring'])/cap,'first_year':(A['setup']+A['recurring'])/cap}
fmea=[['Incomplete packet',7,8,4,'Checklist and assisted intake','Intake lead'],['Wrong eligibility decision',10,3,7,'Independent review sample','Quality lead'],['Queue aging',8,7,3,'Daily age alert; preserve priority rules','Operations lead'],['Channel access barrier',9,4,6,'Usability test and alternate channel','Access lead'],['Unverified savings',7,5,7,'Payroll/budget reconciliation','Finance lead']]; fmea=[r[:4]+[r[1]*r[2]*r[3]]+r[4:] for r in fmea]; fmea.sort(key=lambda r:-r[4])
checks={'baseline rows preserved':len(rows)==9600,'Pareto reconciles':total==sum(r['rework'] for r in rr),'control denominators':all(r[1]==200 for r in control),'DiD reconciles':abs(sens[0][1]-base['did']['mean'])<.002,'fiscal fund split':all(abs(r[6]-r[7]-r[8])<1e-8 for r in fiscal),'base year 1 reconciles':abs(fiscal[5][6]-base['fiscal'][1]['year1_net_cost'])<.01,'cash <= capacity':all(r[4]<=r[3] for r in fiscal)};assert all(checks.values()),checks
out=dict(vsm=vsm,pareto=defects,control=control,pretrend_slope=slope,sensitivity=sens,fiscal=fiscal,thresholds=thresholds,fmea=fmea,checks=checks)
(D/'advanced_results.json').write_text(json.dumps(out,indent=2))
for name,headers in {'vsm':['Group','Period','Queue days','Review days','Touch day equivalent','Mean cycle days','Queue share','Touch share proxy'],'pareto':['Rework case category','Count','Share','Cumulative share'],'control':['Week','N','Rework count','Rate','Baseline center','LCL','UCL','Signal'],'sensitivity':['Specification','Cycle days DiD'],'fiscal':['Scenario','Year','Hours','Capacity value','Cash savings','Expenditure','Net cost','GF net cost','Restricted net cost','Cumulative cost'],'fmea':['Failure mode','Severity','Occurrence','Detection','RPN','Control','Owner']}.items():
 with (D/(name+'.csv')).open('w',newline='') as f: w=csv.writer(f);w.writerow(headers);w.writerows(out[name])
print(json.dumps({'checks':checks,'pretrend':slope,'sensitivity':sens,'thresholds':thresholds,'five_year_net':[(r[0],r[-1]) for r in fiscal if r[1]==5],'post_signals':sum(r[-1]!='Within' for r in control[12:])},indent=2))
