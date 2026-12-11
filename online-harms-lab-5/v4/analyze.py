"""Deterministic synthetic feature benchmark. No actual text or platform observations."""
from pathlib import Path
import json, math
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss, cohen_kappa_score
ROOT=Path(__file__).resolve().parent
rng=np.random.default_rng(4212)
# 240 families x 10 records. Split families before generating records.
families=rng.permutation(240); split={int(f):('train' if i<144 else 'validation' if i<192 else 'test') for i,f in enumerate(families)}
cats=['explicit','implicit','benign','counterspeech','reporting','ambiguous']
features=['surface_signal','context_signal','group_target_signal','endorsement_signal','quotation_signal','uncertainty_signal']
# These are invented feature distributions, not estimates from real language.
means={'explicit':[.83,.72,.78,.85,.12,.14],'implicit':[.25,.72,.72,.73,.13,.28],'benign':[.16,.28,.35,.19,.12,.19],'counterspeech':[.52,.57,.58,.15,.72,.22],'reporting':[.48,.56,.57,.18,.82,.25],'ambiguous':[.32,.49,.46,.47,.34,.85]}
rows=[]
for f in range(240):
    shift=rng.normal(0,.045,6)
    for j in range(10):
        c=rng.choice(cats,p=[.12,.28,.27,.13,.13,.07]); y=int(c in ('explicit','implicit')) if c!='ambiguous' else None
        v=np.clip(np.array(means[c])+shift+rng.normal(0,.21,6),0,1)
        rows.append(dict(id=f'S{f:03}-{j:02}',family=f'F{f:03}',split=split[f],category=c,reference=y,context=rng.choice(['forum-like','feed-like','assistant-like']),**dict(zip(features,v.round(5)))))
df=pd.DataFrame(rows); df.to_csv(ROOT/'data/benchmark.csv',index=False)
train=df[(df.split=='train')&df.reference.notna()]; val=df[(df.split=='validation')&df.reference.notna()]; test=df[(df.split=='test')&df.reference.notna()].copy()
model=LogisticRegression(max_iter=1000,random_state=4212).fit(train[features],train.reference.astype(int))
def counts(y,p):
    y=np.asarray(y);p=np.asarray(p);tp=int(((y==1)&(p==1)).sum());fp=int(((y==0)&(p==1)).sum());tn=int(((y==0)&(p==0)).sum());fn=int(((y==1)&(p==0)).sum());n=len(y)
    div=lambda a,b:a/b if b else None
    pr=div(tp,tp+fp);re=div(tp,tp+fn)
    return dict(n=n,tp=tp,fp=fp,tn=tn,fn=fn,precision=pr,recall=re,f1=div(2*tp,2*tp+fp+fn),fpr=div(fp,fp+tn),accuracy=div(tp+tn,n))
vs=model.predict_proba(val[features])[:,1]
# validation-only selection: max F1 among thresholds with FPR <= 0.10, tie higher threshold
eligible=[]
for t in np.arange(.1,.91,.05):
    t=round(float(t),2); m=counts(val.reference,vs>=t)
    if m['fpr']<=.10: eligible.append((m['f1'],t))
threshold=max(eligible)[1] if eligible else .5
hold=df[df.split=='test'].copy();hold['score']=model.predict_proba(hold[features])[:,1];hold['baseline']=(hold.surface_signal>=.60).astype(int);hold['context_model']=(hold.score>=threshold).astype(int)
hold.to_csv(ROOT/'outputs/test_predictions.csv',index=False)
test=hold[hold.reference.notna()]; metrics={k:counts(test.reference,test[k]) for k in ['baseline','context_model']}
slices=[]
for c in cats[:-1]:
    s=test[test.category==c]
    for k in ['baseline','context_model']: slices.append({'category':c,'model':k,**counts(s.reference,s[k])})
pd.DataFrame(slices).to_csv(ROOT/'outputs/slices.csv',index=False)
# independent simulated rating behavior; not human reliability evidence
rated=df[df.reference.notna()].sample(240,random_state=4212).copy(); y=rated.reference.astype(int).to_numpy();
for name,err in [('coder_a',.08),('coder_b',.10)]:rated[name]=np.where(rng.random(len(y))<err,1-y,y)
rated[['id','reference','coder_a','coder_b']].to_csv(ROOT/'data/simulated_ratings.csv',index=False)
# Descriptive cluster bootstrap of paired implicit recall differences, conditional on synthetic process
imp=test[test.category=='implicit']; groups=imp.groupby('family')[['baseline','context_model']].agg(['sum','count']); arr=np.array([[g.baseline.sum(),g.context_model.sum(),len(g)] for _,g in imp.groupby('family')]); boots=[]
for _ in range(2000):
    z=arr[rng.integers(0,len(arr),len(arr))].sum(axis=0);boots.append((z[1]-z[0])/z[2])
# invented aggregate timeline, not observed migration or exposure
weeks=[]
for w in range(1,13):
    for channel,lag in [('forum-like',0),('feed-like',2),('assistant-like',4)]:
        signal=max(0, w-lag); n=200; ct=int(np.clip(round(8+2.2*signal+rng.normal(0,3)),0,n));weeks.append(dict(week=w,context=channel,records=n,flagged=ct,share=ct/n))
pd.DataFrame(weeks).to_csv(ROOT/'data/illustrative_timeline.csv',index=False)
# validity checks
checks={'unique_ids':df.id.is_unique,'2400_records':len(df)==2400,'family_disjoint':df.groupby('family').split.nunique().max()==1,'split_sizes':df.split.value_counts().to_dict()=={'train':1440,'validation':480,'test':480},'ambiguous_excluded':test.reference.notna().all(),'feature_range':df[features].ge(0).all().all() and df[features].le(1).all().all(),'confusion_totals':all(sum(m[k] for k in ['tp','fp','tn','fn'])==len(test) for m in metrics.values()),'timeline_valid':all(0<=r['flagged']<=r['records'] for r in weeks),'heldout_size':len(hold)==480,'threshold_validation_only':bool(eligible),'ratings_unique':rated.id.is_unique,'predictions_binary':hold[['baseline','context_model']].isin([0,1]).all().all()}
assert all(checks.values()),checks
result={'seed':4212,'threshold':threshold,'sizes':{s:int((df.split==s).sum()) for s in ['train','validation','test']},'labeled_sizes':{s:int(((df.split==s)&df.reference.notna()).sum()) for s in ['train','validation','test']},'metrics':metrics,'slices':slices,'auc':roc_auc_score(test.reference,test.score),'average_precision':average_precision_score(test.reference,test.score),'brier':brier_score_loss(test.reference,test.score),'rating_agreement':float((rated.coder_a==rated.coder_b).mean()),'rating_kappa':cohen_kappa_score(rated.coder_a,rated.coder_b),'implicit_delta_interval':np.quantile(boots,[.025,.975]).tolist(),'ambiguous_review':int(hold.reference.isna().sum()),'checks':{k:bool(v) for k,v in checks.items()},'timeline':weeks,'records':hold[['id','category','context','reference','score','baseline','context_model']].replace({np.nan:None}).to_dict('records')}
(ROOT/'outputs/results.json').write_text(json.dumps(result,indent=2,allow_nan=False)); print(json.dumps({k:v for k,v in result.items() if k not in ('records','timeline','slices')},indent=2))
