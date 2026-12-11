"""V5 diagnostic evaluation. Published aggregates are separate from synthetic features."""
from pathlib import Path
import json, numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, brier_score_loss
R=Path(__file__).resolve().parent
F=['surface_signal','context_signal','group_target_signal','endorsement_signal','quotation_signal','uncertainty_signal']
d=pd.read_csv(R/'v4/data/benchmark.csv'); labeled=d[d.reference.notna()].copy(); tr=labeled[labeled.split=='train']; va=labeled[labeled.split=='validation']; te=labeled[labeled.split=='test']; y=te.reference.to_numpy(int)
models={'Surface logistic':(LogisticRegression(max_iter=1000),F[:1]),'Context logistic':(LogisticRegression(max_iter=1000),F),'Random forest':(RandomForestClassifier(n_estimators=200,min_samples_leaf=8,random_state=505,n_jobs=2),F)}
def metrics(y,p):
 y=np.asarray(y);p=np.asarray(p);tp=int(((y==1)&p).sum());fp=int(((y==0)&p).sum());tn=int(((y==0)&~p).sum());fn=int(((y==1)&~p).sum());div=lambda x,n: x/n if n else None
 return dict(n=len(y),tp=tp,fp=fp,tn=tn,fn=fn,precision=div(tp,tp+fp),recall=div(tp,tp+fn),f1=div(2*tp,2*tp+fp+fn),fpr=div(fp,fp+tn))
thresholds={'Fixed surface rule':.6}; validation=[]
for k,(m,fs) in models.items():
 m.fit(tr[fs],tr.reference.astype(int)); s=m.predict_proba(va[fs])[:,1]; grid=[(t,metrics(va.reference,s>=t)) for t in np.r_[np.arange(.05,1,.025),1.0]]; elig=[(a['f1'],t) for t,a in grid if a['fpr']<=.10]; _,t=max(elig); thresholds[k]=float(t); validation.append(dict(model=k,threshold=float(t),**metrics(va.reference,s>=t)))
# Four paired held-out conditions; no test-driven retraining or threshold changes.
rng=np.random.default_rng(505); raw=te[F].to_numpy(); mu=tr[F].mean().to_numpy(); noise=rng.normal(0,.18,raw.shape); missing=rng.random(raw.shape)<.30
conditions={'Original':raw,'Reduced separation':np.clip(.55*raw+.45*mu+noise,0,1),'30% signal missing':np.where(missing,mu,raw),'Combined stress':np.where(missing,mu,np.clip(.55*raw+.45*mu+noise,0,1))}
rows=[]; slices=[]; preds=[]
for cond,x in conditions.items():
 frame=pd.DataFrame(x,columns=F,index=te.index); scores={'Fixed surface rule':frame[F[0]].to_numpy()};scores.update({k:m.predict_proba(frame[fs])[:,1] for k,(m,fs) in models.items()})
 for k,s in scores.items():
  p=s>=thresholds[k]; a=metrics(y,p); rows.append(dict(condition=cond,model=k,threshold=thresholds[k],**a,auc=roc_auc_score(y,s),brier=None if k=='Fixed surface rule' else brier_score_loss(y,s)))
  for c in ['explicit','implicit','benign','counterspeech','reporting']:
   mask=te.category.to_numpy()==c; slices.append(dict(condition=cond,model=k,category=c,**metrics(y[mask],p[mask])))
  for id_,family,c,yy,ss,pp in zip(te.id,te.family,te.category,y,s,p):preds.append(dict(condition=cond,model=k,id=id_,family=family,category=c,reference=int(yy),score=float(ss),prediction=int(pp)))
# Historical published aggregate accuracy, Table 2; not a new model evaluation.
pub=pd.read_csv(R/'data/hatecheck_published.csv'); pub['balanced_accuracy_pct']=(pub.hateful_accuracy_pct+pub.non_hateful_accuracy_pct)/2;pub['label_gap_pp']=pub.hateful_accuracy_pct-pub.non_hateful_accuracy_pct;pub['weighted_reconstructed_pct']=(pub.hateful_accuracy_pct*2563+pub.non_hateful_accuracy_pct*1165)/3728
pd.DataFrame(rows).to_csv(R/'outputs/stress_metrics.csv',index=False);pd.DataFrame(slices).to_csv(R/'outputs/stress_slices.csv',index=False);pd.DataFrame(preds).to_csv(R/'outputs/stress_predictions.csv',index=False);pd.DataFrame(validation).to_csv(R/'outputs/validation_thresholds.csv',index=False);pub.to_csv(R/'outputs/hatecheck_secondary_analysis.csv',index=False)
checks={'unique_records':d.id.is_unique,'family_disjoint':d.groupby('family').split.nunique().max()==1,'test_count':len(te)==443,'ambiguous_review':len(d[(d.split=='test')&d.reference.isna()])==37,'conditions':len(conditions)==4,'models':len(thresholds)==4,'metrics_rows':len(rows)==16,'slices_rows':len(slices)==80,'same_test_ids':all(len(g)==443 and g.id.is_unique for _,g in pd.DataFrame(preds).groupby(['condition','model'])),'confusion_totals':all(sum(r[x] for x in ['tp','fp','tn','fn'])==443 for r in rows),'thresholds_locked':all(r['threshold']==thresholds[r['model']] for r in rows),'validation_fpr_guardrail':all(r['fpr']<=.1 for r in validation),'public_denominator':2563+1165==3728,'public_rounding_reconciles':(abs(pub.weighted_reconstructed_pct-pub.total_accuracy_pct)<.11).all(),'stress_bounded':all(np.isfinite(x).all() and (x>=0).all() and (x<=1).all() for x in conditions.values()),'no_raw_text':set(d.columns)==set(['id','family','split','category','reference','context']+F)}
assert all(checks.values()),checks
out=dict(metrics=rows,slices=slices,validation=validation,public=pub.to_dict('records'),checks={k:bool(v) for k,v in checks.items()},missing_fraction=float(missing.mean()))
(R/'outputs/v5_results.json').write_text(json.dumps(out,indent=2,allow_nan=False));print(pd.DataFrame(rows)[['condition','model','f1','recall','fpr']].to_string(index=False));print(pub.to_string(index=False));print('Passed',len(checks))
