"""Generate explicitly fictional dual-reviewer and extraction training records."""
from pathlib import Path
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1]; D=ROOT/'data'; D.mkdir(exist_ok=True)
rng=np.random.default_rng(20261215)
topics=['School-day tutoring','After-school tutoring','Small-group math instruction','Peer-assisted mathematics','Online supplementary tutoring','Individual tutoring']
sources=['Mock ERIC feed','Mock education index','Mock trial register','Mock hand-search']
excluded=['Wrong population','Wrong intervention','No eligible comparator','Wrong outcome','Ineligible design','Duplicate study report']
def flip(x,p): return ('Exclude' if x=='Include' else 'Include') if rng.random()<p else x
rows=[]; screens=[]; full=[]; extract=[]; ratings=[]; dual=[]
order=rng.permutation(260); at=set(order[:60]); fi=set(order[:36]); missing=set(order[:4])
for i in range(260):
    cid=f'M{i+1:03d}'; y=int(rng.integers(2008,2026)); title=f'{topics[i%len(topics)]}: fictional evaluation {i+1:03d}'
    keep='Include' if i in at else 'Exclude'
    rows.append(dict(record_id=f'R{i+1:03d}',canonical_id=cid,source=sources[i%4],title=title,year=y,duplicate=False,duplicate_of='',provenance='SIMULATED; no source paper'))
    a,b=flip(keep,.07),flip(keep,.09)
    screens.append(dict(canonical_id=cid,reviewer_a=a,reviewer_b=b,disagreement=a!=b,adjudicated=keep,reason='Potentially eligible' if i in at else excluded[i%5],adjudicator='Scripted training key'))
    if i not in at: continue
    final='Include' if i in fi else 'Exclude'; a,b=flip(final,.08),flip(final,.10)
    reason='Eligible' if i in fi else excluded[i%len(excluded)]
    full.append(dict(canonical_id=cid,reviewer_a=a,reviewer_b=b,disagreement=a!=b,adjudicated=final,reason=reason,adjudicator='Scripted training key'))
    if i not in fi: continue
    design='Randomized' if rng.random()<.62 else 'Quasi-experimental'; nt,nc=map(int,rng.integers(45,240,2)); st,sc=map(float,rng.uniform(8,16,2))
    mc=float(rng.uniform(45,70)); mt=mc+(rng.normal(.22,.24)+(0.12 if design=='Quasi-experimental' else 0))*np.sqrt((st**2+sc**2)/2)
    attr=float(rng.uniform(.01,.31)); base=float(abs(rng.normal(.12,.12))); sequence='Documented' if design=='Randomized' and rng.random()<.9 else ('Unclear' if design=='Randomized' else 'Not randomized')
    measure='Comparable' if rng.random()<.90 else 'Unclear'; conf='No evident concern' if design=='Randomized' or rng.random()<.6 else 'Potential confounding'
    flag='Higher concern' if (attr>.20 or base>.25 or sequence=='Unclear' or measure=='Unclear' or conf=='Potential confounding') else 'Lower concern'
    ratings.append(dict(canonical_id=cid,design=design,assignment=sequence,overall_attrition=round(attr,3),abs_baseline_smd=round(base,3),outcome_comparability=measure,confounding_flag=conf,training_flag=flag,official_wwc_rating='Not assessed'))
    raw=dict(canonical_id=cid,design=design,n_t=nt,n_c=nc,mean_t=round(mt,3) if i not in missing else np.nan,mean_c=round(mc,3),sd_t=round(st,3),sd_c=round(sc,3),quality_flag=flag,extraction_status='Incomplete' if i in missing else 'Complete',source_pointer=f'Fictional packet {cid}, Table A (scripted)',provenance='SYNTHETIC')
    extract.append(raw)
    for field in ['n_t','n_c','mean_t','mean_c','sd_t','sd_c']:
        v=raw[field]; av=v; bv=v
        if pd.notna(v) and rng.random()<.045: bv=round(v+1 if field.startswith('n_') else v+.25,3)
        dual.append(dict(canonical_id=cid,field=field,reviewer_a=av,reviewer_b=bv,discrepancy=(pd.notna(v) and av!=bv),adjudicated_value=v,rule='Scripted canonical value; missing remains missing'))
for j,i in enumerate(rng.choice(260,40,replace=False)):
    copy=rows[i].copy(); copy.update(record_id=f'R{261+j:03d}',source=sources[(i+1)%4],duplicate=True,duplicate_of=rows[i]['record_id']);rows.append(copy)
for name,obj in [('mock_search_records',rows),('mock_title_abstract',screens),('mock_full_text',full),('mock_extraction',extract),('mock_quality_appraisal',ratings),('mock_extraction_dual',dual)]:
    pd.DataFrame(obj).to_csv(D/(name+'.csv'),index=False)
