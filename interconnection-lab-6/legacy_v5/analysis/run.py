"""Synthetic planning triage, not actual tariff screens or engineering. Python 3 stdlib."""
import csv, random, statistics as st, json, pathlib, collections, itertools
ROOT=pathlib.Path(__file__).resolve().parents[1]; D=ROOT/'data'; D.mkdir(exist_ok=True)
r=random.Random(541920)
def write(name,rows):
    with (D/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
feeders=[]
for i in range(36):
    thermal=r.randint(250,2200); voltage=r.randint(150,1800); protection=r.randint(200,2000)
    feeders.append(dict(feeder=f'F{i+1:02}',area=['Metro','Coastal','Inland'][i%3],thermal_kw=thermal,voltage_kw=voltage,protection_kw=protection,load_headroom_kw=r.randint(300,2500),planning_export_kw=min(thermal,voltage,protection)))
apps=[]
for i in range(600):
    f=r.choice(feeders); typ=r.choices(['PV','Storage','PV+storage','Load only'],[35,20,25,20])[0]; kw=r.randint(10,550); load=r.randint(30,900) if typ=='Load only' else r.choice([0,0,0,r.randint(20,250)]); export=0 if typ=='Load only' else r.choice([0,kw//2,kw,kw]);
    apps.append(dict(id=f'A{i+1:04}',feeder=f['feeder'],area=f['area'],technology=typ,kw=0 if typ=='Load only' else kw,storage_kwh=kw*r.choice([2,4]) if 'torage' in typ else 0,requested_export_kw=export,import_kw=load,complete=int(r.random()<.87),equipment_documented=int(r.random()<.92),jurisdiction='Review wholesale' if typ!='Load only' and r.random()<.06 else 'State pathway assumed',flex_eligible=int(export>0 and 'torage' in typ and r.random()<.65),priority_area=int(r.random()<.35),base_days=r.randint(15,45),line_extension=int(load>200),service_extension=int(load>0)))
write('feeders.csv',feeders);write('applications.csv',apps)
def simulate(policy='baseline',margin=0.15,flex_fraction=.5,cost_multiplier=1):
    ex={f['feeder']:int(f['planning_export_kw']*(1-margin)) for f in feeders}; im={f['feeder']:int(f['load_headroom_kw']*(1-margin)) for f in feeders}; rows=[]
    for a in apps:
        f=a['feeder']; e=a['requested_export_kw']; l=a['import_kw']; cost=0; days=None; reserved=0; reserved_load=0; mode='none'; status=''
        if a['jurisdiction']!='State pathway assumed':status='Jurisdiction review'
        elif not a['complete'] or (a['technology']!='Load only' and not a['equipment_documented']):status='Documentation hold'
        elif l>im[f]:status='Engineering referral'
        elif e<=ex[f]:status='Candidate for review';mode='requested';reserved=e;reserved_load=l
        elif policy=='flex' and a['flex_eligible'] and int(e*flex_fraction)>0 and int(e*flex_fraction)<=ex[f]:status='Candidate for review';mode='conditional export';reserved=int(e*flex_fraction);reserved_load=l
        else:status='Engineering referral'
        if status=='Candidate for review':
            ex[f]-=reserved;im[f]-=reserved_load; days=max(1,a['base_days']-(7 if policy=='process' else 3 if policy=='flex' else 0)+(12 if mode=='conditional export' else 0));cost=round((1500+reserved*8+reserved_load*6+(2500 if mode=='conditional export' else 0))*cost_multiplier)
        elif status=='Engineering referral': days=a['base_days']+75;cost=round((25000+max(0,e-ex[f])*120+max(0,l-im[f])*100)*cost_multiplier)
        rows.append(dict(id=a['id'],policy=policy,feeder=f,technology=a['technology'],priority_area=a['priority_area'],status=status,mode=mode,allocated_export_kw=reserved,allocated_load_kw=reserved_load,modeled_days=days,illustrative_cost_usd=cost if days is not None else None))
    assert min(ex.values())>=0 and min(im.values())>=0
    return rows

def summarize(rows):
    n=len(rows); c=[x for x in rows if x['status']=='Candidate for review']; t=[x for x in rows if x['modeled_days'] is not None]; p=[x for x in rows if x['priority_area']]; q=[x for x in rows if not x['priority_area']]; rate=lambda z: sum(x['status']=='Candidate for review' for x in z)/len(z)
    return dict(policy=rows[0]['policy'],applications=n,candidates=len(c),referrals=sum(x['status']=='Engineering referral' for x in rows),holds=sum(x['status']=='Documentation hold' for x in rows),jurisdiction_review=sum(x['status']=='Jurisdiction review' for x in rows),conditional=sum(x['mode']=='conditional export' for x in rows),allocated_export_kw=sum(x['allocated_export_kw'] for x in rows),allocated_load_kw=sum(x['allocated_load_kw'] for x in rows),median_days=st.median(x['modeled_days'] for x in t),timed_cases=len(t),cost_usd=sum(x['illustrative_cost_usd'] for x in t),priority_candidate_pct=round(100*rate(p),2),other_candidate_pct=round(100*rate(q),2))
allrows=[];summary=[]
for policy in ['baseline','process','flex']:
    rows=simulate(policy); allrows+=rows;summary.append(summarize(rows))
write('scenario_results.csv',allrows);write('policy_summary.csv',summary)
sens=[]
for m,ff,cm in itertools.product([.05,.15,.25],[.25,.5,.75],[.8,1,1.3]):
    s=summarize(simulate('flex',m,ff,cm));sens.append(dict(margin=m,flex_fraction=ff,cost_multiplier=cm,**s))
write('sensitivity.csv',sens)
checks=[]
def check(name,condition):
    assert condition,name;checks.append({'check':name,'result':'PASS'})
check('600 unique applications',len({a['id'] for a in apps})==600);check('36 unique feeders',len({f['feeder'] for f in feeders})==36);check('1800 scenario records',len(allrows)==1800);check('27 sensitivity scenarios',len(sens)==27)
for s in summary:check(s['policy']+' reconciles statuses',sum(s[k] for k in ['candidates','referrals','holds','jurisdiction_review'])==600)
for policy in ['baseline','process','flex']:
    rows=[x for x in allrows if x['policy']==policy]
    for f in feeders:
        z=[x for x in rows if x['feeder']==f['feeder']];check(policy+' '+f['feeder']+' export budget',sum(x['allocated_export_kw'] for x in z)<=int(f['planning_export_kw']*.85));check(policy+' '+f['feeder']+' import budget',sum(x['allocated_load_kw'] for x in z)<=int(f['load_headroom_kw']*.85))
check('No allocation for holds/referrals',all(x['allocated_export_kw']==x['allocated_load_kw']==0 for x in allrows if x['status']!='Candidate for review'))
check('No load-only export',all(x['allocated_export_kw']==0 for x in allrows if x['technology']=='Load only'))
check('Process option preserves technical triage',all(x['status']==y['status'] for x,y in zip(allrows[:600],allrows[600:1200])))
check('Conditional only flex',all(x['policy']=='flex' for x in allrows if x['mode']=='conditional export'))
check('No timeline assigned to documentation/jurisdiction holds',all(x['modeled_days'] is None for x in allrows if x['status'] in ['Documentation hold','Jurisdiction review']))
write('validation.csv',checks)
(ROOT/'analysis'/'results.json').write_text(json.dumps(dict(summary=summary,sensitivity=sens,checks=len(checks)),indent=2));print(json.dumps(summary,indent=2));print(len(checks),'checks passed')
