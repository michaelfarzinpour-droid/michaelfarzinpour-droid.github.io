"""Deterministic fictional operational data; stdlib only."""
import csv,json,random,statistics,math
from pathlib import Path
D=Path(__file__).parent/'data'
def write(name,rows):
    with (D/(name+'.csv')).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def ci(k,n):
    p=k/n;z=1.96;den=1+z*z/n;mid=(p+z*z/(2*n))/den;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den;return [round(100*(mid-h),2),round(100*(mid+h),2)]
def summarize(rows):
    n=len(rows);k=sum(r['issue'] for r in rows);closed=sorted(r['elapsed'] for r in rows if r['status']=='Closed');return dict(n=n,issues=k,issue_rate=round(100*k/n,4),ci95=ci(k,n),review_rate=round(100*sum(r['review'] for r in rows)/n,2),open=n-len(closed),median=round(statistics.median(closed),2) if closed else None,p90=closed[math.ceil(.9*len(closed))-1] if closed else None)
def generate():
    rng=random.Random(343030);rows=[]
    for w in range(1,25):
        for p in ('E-Verify','SAVE'):
            for t in ('A','B'):
                for i in range(75):
                    pilot=w>12 and t=='B';issue=int(rng.random()<(.08 if pilot else .15)+(0.02 if p=='SAVE' else 0));review=int(rng.random()<(.24 if p=='SAVE' else .14));duration=round(max(.05,rng.lognormvariate(.4 if review else -1,.8)+.8*issue),2);age=round((25-w)*5-rng.uniform(0,4.8),2)
                    rows.append(dict(case_id=f'SYN-{len(rows)+1:05}',week=w,program=p,team=t,phase='Pilot' if w>12 else 'Baseline',prompt=int(pilot),issue=issue,review=review,status='Closed' if duration<=age else 'Open',elapsed=min(age,duration)))
    return rows

def main():
    rows=generate();assert len(rows)==7200 and len({r['case_id'] for r in rows})==7200;assert all(r['elapsed']>=0 for r in rows)
    write('synthetic_cases',rows)
    weekly=[]; cohorts=[];contrasts=[]
    for w in range(1,25):
        for p in ('E-Verify','SAVE'):
            for t in ('A','B'):
                s=summarize([r for r in rows if r['week']==w and r['program']==p and r['team']==t]);weekly.append(dict(week=w,program=p,team=t,**{k:v for k,v in s.items() if k!='ci95'}))
    for p in ('All','E-Verify','SAVE'):
        rr=[r for r in rows if p=='All' or r['program']==p];rates={}
        for t in ('A','B'):
            for phase in ('Baseline','Pilot'):
                s=summarize([r for r in rr if r['team']==t and r['phase']==phase]);cohorts.append(dict(program=p,team=t,phase=phase,**s));rates[t,phase]=s['issues']/s['n']
        did=100*((rates['B','Pilot']-rates['B','Baseline'])-(rates['A','Pilot']-rates['A','Baseline']));contrasts.append(dict(program=p,did_pp=round(did,4)))
    # Deliberately contaminated ingest fixture: 12 duplicates, 8 unknown IDs, 10 missing issue flags. First occurrence retained, missing flags quarantined.
    ingest=[dict(case_id=r['case_id'],issue=r['issue']) for r in rows];missing={r['case_id'] for r in ingest[:10]}
    for r in ingest[:10]:r['issue']=''
    ingest+= [dict(r) for r in ingest[100:112]]+[dict(case_id=f'UNKNOWN-{i}',issue=0) for i in range(8)]
    write('reconciliation_fixture',ingest);seen=set();known={r['case_id'] for r in rows};exceptions=[];valid=[]
    for i,r in enumerate(ingest,1):
        key=r['case_id'];reason='unknown ID' if key not in known else 'duplicate' if key in seen else 'missing flag' if r['issue']=='' else ''
        if key in known:seen.add(key)
        if reason:exceptions.append(dict(row=i,case_id=key,reason=reason,disposition='quarantine; investigate'))
        else:valid.append(r)
    assert len(exceptions)==30 and len(valid)==7190 and len(ingest)==7220
    write('reconciliation_exceptions',exceptions);write('weekly_metrics',weekly);write('cohorts',cohorts);write('contrasts',contrasts)
    assert sum(r['n'] for r in weekly)==7200 and sum(r['issues'] for r in weekly)==sum(r['issue'] for r in rows)
    sensitivity=[]
    for drop in (0,1,2):
        rr=[r for r in rows if r['week']<=24-drop];rates={}
        for t in ('A','B'):
            for ph in ('Baseline','Pilot'):
                group=[r for r in rr if r['team']==t and r['phase']==ph];rates[t,ph]=sum(r['issue'] for r in group)/len(group)
        sensitivity.append(dict(excluded_final_weeks=drop,did_pp=round(100*(rates['B','Pilot']-rates['B','Baseline']-rates['A','Pilot']+rates['A','Baseline']),4),n=len(rr)))
    write('sensitivity',sensitivity)
    out=dict(overall=summarize(rows),weekly=weekly,cohorts=cohorts,contrasts=contrasts,sensitivity=sensitivity,reconciliation=dict(raw=len(ingest),accepted=len(valid),quarantined=len(exceptions)))
    (D/'metrics.json').write_text(json.dumps(out));print(json.dumps({k:out[k] for k in ('overall','contrasts','sensitivity','reconciliation')},indent=2))
if __name__=='__main__':main()
