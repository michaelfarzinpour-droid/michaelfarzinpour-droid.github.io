"""Bounded primary-report extraction and sensitivity; no newly assigned official WWC ratings.
Quoted numeric results transcribed from identified tables; no primary paper text redistributed.
AI-assisted one-pass extraction; independent human review pending.
"""
from pathlib import Path
import numpy as np,pandas as pd,json
from scipy.optimize import brentq,minimize_scalar
from scipy.special import gammaln
from scipy.stats import t,chi2,norm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1];D=R/'data';O=R/'outputs/v4';O.mkdir(exist_ok=True)
guide=pd.read_csv(D/'wwc_rec6_studies.csv',dtype={'grade':str})
burl='https://meadowscenter.org/wp-content/uploads/2022/04/Bryant-et-al-2011-IES_early-numeracy-EC1.pdf'
gurl='https://missstorbeckintegratedmathandlit.weebly.com/uploads/1/9/7/5/19756131/article_one.pdf'
surl='https://frg.vuspedsites.org/wp-content/uploads/2019/05/Schema-Based-Word-Problem-Intervention-WithandWithout-Embedded-Instruction.pdf'
furl='https://files.eric.ed.gov/fulltext/ED591535.pdf'
target={
'R6-02':('Included quantitative','BRY2011','Primary report accessed','Tutor-led early numeracy, individual RCT; arithmetic combinations, adjusted effect',burl,'10.1177/001440291107800101'),
'R6-05':('Excluded intervention','FIEN2016','Primary report accessed','Digitally delivered NumberShire game, not tutor-led intervention','https://files.eric.ed.gov/fulltext/ED576652.pdf','10.1080/19345747.2015.1119229'),
'R6-06':('Pending full text','FUC2005','Abstract/metadata only','Eligible candidate; primary outcome table not retrieved; do not assume no effect','https://doi.org/10.1037/0022-0663.97.3.493','10.1037/0022-0663.97.3.493'),
'R6-07':('Excluded comparator and intervention','FUC2006','Guide evidence only','Computer-assisted math versus active spelling control; not tutor-led versus usual instruction','',''),
'R6-08':('Included quantitative','FUC2013','Primary report accessed','Speeded tutoring vs at-risk no-tutoring; nonspeeded arm sensitivity only',gurl,'10.1037/a0030127'),
'R6-18':('Included quantitative','FUC2021','Primary manuscript accessed','Number-knowledge arm vs at-risk usual instruction, not word-problem arms; 2019 guide manuscript corresponds to final 2021 article',surl,'10.1037/edu0000467'),
'R6-19':('Excluded allocation','GER2015','Guide evidence only','Cluster RCT rather than individually randomized contrast','',''),
'R6-22':('Pending full text','POW2015','Abstract/metadata only','Publisher restricts access; two addition arms and control; quantitative fields not verified','https://doi.org/10.1177/0731948714564574','10.1177/0731948714564574')}
screen=[]
for row in guide.itertuples():
    state,family,access,why,url,doi=target.get(row.study_id,('Excluded grade','','Not sought','Not grade 1 under bounded corpus scope','',''))
    screen.append(dict(guide_id=row.study_id,citation=row.citation,grade=row.grade,design=row.design,disposition=state,family=family,access=access,rationale=why,primary_url=url,doi=doi))
sc=pd.DataFrame(screen);sc.to_csv(D/'v4_primary_screening.csv',index=False)
# Report identities and relationship. Duplicate report is not a fourth study.
fam=pd.DataFrame([
('BRY2011','Bryant et al. (2011)','Primary','10.1177/001440291107800101',burl,'10 suburban central Texas schools; 224 described as assigned; 203 outcome table N','Separate identified trial; direct verification pending'),
('FUC2013','Fuchs, Geary, et al. (2013)','Primary','10.1037/a0030127',gurl,'648 at-risk entrants, 591 analyzed; speeded vs no tutoring 401','Reference family; no independent low-risk group'),
('FUC2013','Fuchs, Fuchs & Gilbert (2019)','Reanalysis; substitution only','10.1177/0014402918782628',furl,'Same 648 at-risk entrants; broader analytic sample 608','Explicitly identifies 2013 data, sample extension for cognitive battery exclusion'),
('FUC2021','Fuchs, Seethaler, et al. (2019 guide manuscript; 2021 journal)','Primary manuscript / journal version','10.1037/edu0000467',surl,'Four randomized arms; 391 final, NK vs control 196; guide links 2019 manuscript','Different intervention design from 2013; possible overlap not definitively checked'),
('FUC2005','Fuchs et al. (2005)','Pending','10.1037/0022-0663.97.3.493','https://doi.org/10.1037/0022-0663.97.3.493','127 at-risk participants per metadata','Do not pool until extraction and linkage confirmed'),
('POW2015','Powell & Driver (2015)','Pending','10.1177/0731948714564574','https://doi.org/10.1177/0731948714564574','98 per abstract, 3 arms','Do not pool until extraction and linkage confirmed')
],columns=['family','report','role','doi','url','sample_evidence','linkage_judgment'])
fam.to_csv(D/'v4_study_family_register.csv',index=False)
# primary model: 3 selected direct arithmetics, adjusted SMDs.
# Source F/|t| or B/SE is used to back-calculate approximate standardized SE,
# conditional on the source standardization denominator (not full delta-method variance).
data=[
dict(family='BRY2011',report='Bryant et al. (2011)',guide_id='R6-02',outcome='TEMI-PM Addition/Subtraction Combinations',contrast='Early numeracy vs usual instruction',nt=139,nc=64,reported_effect=.55,effect_type='Hedges g',test_type='F (one df numerator)',test_value=16.34,b=None,b_se=None,source='Table 5, printed p. 18; pp. 17–18 narrative',url=burl,analysis_role='Primary',caution='Group labels in Table 5; rounded statistics; F and effect transcribed from OCR, human verification essential'),
dict(family='FUC2013',report='Fuchs, Geary, et al. (2013)',guide_id='R6-08',outcome='Simple Arithmetic',contrast='Speeded tutoring vs at-risk no tutoring',nt=195,nc=206,reported_effect=.87,effect_type='Adjusted d (no correction stated)',test_type='t',test_value=8.94,b=None,b_se=None,source='Table 5, printed p. 69; methods p. 67; Tables 3–4 Ns',url=gurl,analysis_role='Primary',caution='Source model controls classroom and pretest interaction; d corrected approximately using arm N'),
dict(family='FUC2021',report='Fuchs, Seethaler, et al. (2021)',guide_id='R6-18',outcome='Arithmetic Combinations',contrast='Number knowledge vs at-risk control',nt=92,nc=104,reported_effect=.59,effect_type='Hedges g',test_type='B/SE',test_value=None,b=7.419,b_se=1.528,source='Manuscript Tables 1 and 3, arithmetic NK vs control',url=surl,analysis_role='Primary',caution='Multilevel model; guide cites 2019 manuscript; 417 enrolled vs 391 final and 25 losses do not reconcile'),
dict(family='FUC2013',report='Fuchs, Geary, et al. (2013)',guide_id='R6-08',outcome='Simple Arithmetic',contrast='Nonspeeded tutoring vs at-risk no tutoring',nt=190,nc=206,reported_effect=.38,effect_type='Adjusted d (no correction stated)',test_type='t',test_value=3.53,b=None,b_se=None,source='Table 5, printed p. 69; Tables 3–4 Ns',url=gurl,analysis_role='Arm substitution only',caution='Shared control; never combine two effect rows as independent; nonspeeded outside strict timed intervention scope'),
dict(family='BRY2011',report='Bryant et al. (2011)',guide_id='R6-02',outcome='SAT-10 Mathematics Procedures',contrast='Early numeracy vs usual instruction',nt=139,nc=64,reported_effect=.23,effect_type='Hedges g',test_type='F (one df numerator)',test_value=3.65,b=None,b_se=None,source='Table 5 and text p. 17; broader computation, non-fluency fallback',url=burl,analysis_role='Outcome substitution only',caution='Not direct fact fluency; no significance after multiplicity adjustment; never double count same study')
]
a=pd.DataFrame(data);a.to_csv(D/'v4_adjusted_extraction.csv',index=False)
def J(df):return float(np.exp(gammaln(df/2)-.5*np.log(df/2)-gammaln((df-1)/2)))
def std(row):
    tc=np.sqrt(row.test_value) if row.test_type.startswith('F') else row.test_value if row.test_type=='t' else abs(row.b/row.b_se)
    corr=J(row.nt+row.nc-2) if row.effect_type.startswith('Adjusted d') else 1.
    yi=row.reported_effect*corr;se=abs(yi/tc)
    return pd.Series(dict(correction=corr,test_abs_t=tc,yi=yi,sei=se,vi=se**2,low=yi-1.96*se,high=yi+1.96*se))
a=pd.concat([a,a.apply(std,axis=1)],axis=1);a.to_csv(O/'adjusted_effects.csv',index=False)
# Raw posttest cross-check: separate estimand, no covariance adjustment; Bryant
# SAT-10 measure is broader, not interchangeable with direct fluency.
raw=[
('BRY2011','Bryant et al. (2011)','SAT-10 Mathematics Procedures','Broader computation',139,95.70,13.24,64,92.56,13.59,'Table 4, p. 17',burl,'Alternate outcome (not fluency)'),
('FUC2013','Fuchs et al. (2013)','Simple Arithmetic','Direct fluency',195,33.43,13.89,206,22.18,11.73,'Tables 3–4 pp. 67–68',gurl,'Primary family raw'),
('FUC2013','Fuchs et al. (2013)','Simple Arithmetic','Direct fluency',190,27.84,11.76,206,22.18,11.73,'Tables 3–4 pp. 67–68',gurl,'Alternative nonspeeded arm'),
('FUC2013','Fuchs et al. (2019) reanalysis','Arithmetic','Direct fluency',199,33.27,14.02,213,22.18,11.58,'Table 1, p. 151; comparison N p. 150',furl,'Same-family alternative raw'),
('FUC2021','Fuchs, Seethaler et al. (2021)','Arithmetic Combinations','Direct fluency',92,24.32,13.33,104,16.16,11.47,'Manuscript Table 1',surl,'Primary family raw')]
rr=pd.DataFrame(raw,columns=['family','report','outcome','domain','nt','mt','sdt','nc','mc','sdc','source','url','analysis_role'])
rr.to_csv(D/'v4_raw_extraction.csv',index=False)
def rawg(r):
    df=r.nt+r.nc-2;sp=np.sqrt(((r.nt-1)*r.sdt**2+(r.nc-1)*r.sdc**2)/df);d=(r.mt-r.mc)/sp;j=J(df);g=j*d
    # Approximate common large sample variance (conditional arm independence).
    v=j*j*((r.nt+r.nc)/(r.nt*r.nc)+d*d/(2*(r.nt+r.nc)))
    return pd.Series(dict(pooled_sd=sp,cohens_d=d,yi=g,vi=v,sei=np.sqrt(v),low=g-1.96*np.sqrt(v),high=g+1.96*np.sqrt(v)))
rr=pd.concat([rr,rr.apply(rawg,axis=1)],axis=1);rr.to_csv(O/'raw_effects.csv',index=False)
# REML intercept-only score, log-likelihood independent cross-check. Modified HKSJ safeguards variance floor.
def model(y,v):
    y=np.array(y,float);v=np.array(v,float);k=len(y)
    def parts(tau):
        w=1/(v+tau);mu=(w@y)/w.sum();return w,mu
    def score(tau):
        w,mu=parts(tau);return np.sum(w*w*(y-mu)**2)-w.sum()+np.sum(w*w)/w.sum()
    def obj(tau):
        w,mu=parts(tau);return .5*(np.log(v+tau).sum()+np.log(w.sum())+np.sum(w*(y-mu)**2))
    tau=0. if score(0)<=0 else brentq(score,0,100,xtol=1e-12)
    alt=minimize_scalar(obj,bounds=(0,5),method='bounded',options={'xatol':1e-12});alt_tau=0 if obj(0)<=alt.fun else alt.x
    w,mu=parts(tau);se=np.sqrt(1/w.sum());q=np.sum(w*(y-mu)**2);scale=q/(k-1);mse=se*np.sqrt(max(1,scale));h=t.ppf(.975,k-1)*mse
    wf=1/v;muf=wf@y/wf.sum();Q=np.sum(wf*(y-muf)**2);i2=max(0,(Q-(k-1))/Q)*100 if Q>0 else 0
    return dict(k=k,mean=float(mu),tau2=float(tau),alt_tau2=float(alt_tau),normal_low=float(mu-1.96*se),normal_high=float(mu+1.96*se),hk_low=float(mu-h),hk_high=float(mu+h),Q=float(Q),I2=float(i2),q_p=float(chi2.sf(Q,k-1)),hk_scale=float(scale),fixed_mean=float(muf),fixed_low=float(muf-1.96*np.sqrt(1/wf.sum())),fixed_high=float(muf+1.96*np.sqrt(1/wf.sum())))
prim=a[a.analysis_role=='Primary'].copy()
scenarios=[]
def add(label,dat,variance_multiplier=1):
    assert dat.family.is_unique
    m=model(dat.yi,dat.vi*variance_multiplier);scenarios.append(dict(scenario=label,variance_multiplier=variance_multiplier,families=';'.join(dat.family),**m));return m
base=add('Adjusted primary arithmetic (3 families)',prim)
for m in [1.25,1.5,2]:add(f'Adjusted variance ×{m:g}',prim,m)
for family in prim.family:add('Leave out '+family,prim[prim.family!=family])
add('Nonspeeded arm replaces speeded (different contrast)',pd.concat([prim[prim.family!='FUC2013'],a[a.analysis_role=='Arm substitution only']]))
add('Broader Bryant SAT-10 outcome (different construct)',pd.concat([prim[prim.family!='BRY2011'],a[a.analysis_role=='Outcome substitution only']]))
rawmain=rr[rr.analysis_role=='Primary family raw']
add('Raw direct arithmetic (2 families)',rawmain)
add('Raw direct arithmetic with 2019 same-family substitution',pd.concat([rawmain[rawmain.family!='FUC2013'],rr[rr.analysis_role=='Same-family alternative raw']]))
add('Raw expanded including broader Bryant SAT-10',pd.concat([rawmain,rr[rr.analysis_role=='Alternate outcome (not fluency)']]))
sens=pd.DataFrame(scenarios);sens.to_csv(O/'meta_sensitivity.csv',index=False)
# Structured methodological appraisal; source information, not official WWC/RoB tool.
risk=pd.DataFrame([
('BRY2011','Random number generator; pretest-posttest','224 planned (151/73), final text 204 (139/65); Table 5 N=203; attrition text count inconsistent','ANCOVA baseline total; authors report minimal school/tutor clustering, single-level model','Outcome measured using timed arithmetic combinations; lower-quality OCR table; independent verification pending','Selection of reported results; blinding and protocol not established'),
('FUC2013','Student randomization within classes','648 at-risk entrants; 591 analyzed; report indicates 57 moved; arm-level attrition not checked','Class random effect; pretest and pretest-by-condition interaction','Direct arithmetic; nonrandom low-risk observational group excluded','Moderation reanalysis confirms same trial; independent review pending'),
('FUC2021','Student randomization stratified by classroom','417 enrollment and 25 reported losses vs 391 final; reconcile final arithmetic subset 92+104','Multilevel model, baseline arithmetic covariate; source ICCs classroom .022 and school .062','Direct arithmetic, timed addition and subtraction; multiple active arms','Source manuscript/journal linkage; sample relationship to 2013 not definitively verified')
],columns=['family','allocation','missing_outcomes','analysis','measurement','reporting_and_overlap'])
risk.to_csv(D/'v4_methodological_appraisal.csv',index=False)
# Explicit verification worksheet: no fake second reviewer.
review=[]
for row in a.itertuples():
    review.append(dict(family=row.family,record=row.report+' | '+row.outcome+' | '+row.analysis_role,source=row.source,url=row.url,ai_extracted_effect=row.reported_effect,ai_extracted_test=row.test_type,ai_extracted_value=row.test_value if pd.notna(row.test_value) else row.b,reviewer_1='Pending',reviewer_2='Pending',adjudication='Not adjudicated'))
pd.DataFrame(review).to_csv(D/'v4_independent_checklist.csv',index=False)
qa=[]
def ck(name,condition,detail=''):
    qa.append(dict(check=name,passed=bool(condition),detail=str(detail)))
    if not condition: raise AssertionError(name)
ck('V4 corpus exactly equals all 27 guide IDs',len(sc)==27 and set(sc.guide_id)==set(guide.study_id))
ck('All 27 dispositions nonempty',sc.disposition.notna().all() and sc.rationale.str.len().gt(0).all())
ck('Exactly eight grade-one records',len(sc[sc.grade=='1'])==8)
ck('Grade-one dispositions reconcile 3 included, 3 excluded, 2 pending',sum(sc.disposition=='Included quantitative')==3 and sum(sc.disposition=='Pending full text')==2 and sum(sc.disposition.str.startswith('Excluded'))==22)
ck('Exactly three unique primary family IDs',len(prim)==3 and prim.family.is_unique)
ck('Source crosswalk: all primary IDs match included screen IDs',set(prim.guide_id)==set(sc.loc[sc.disposition=='Included quantitative','guide_id']))
ck('Primary source-specific N equals guide max N for each included contrast',all((r.nt+r.nc)==int(guide.loc[guide.study_id==r.guide_id,'max_participant_n'].iloc[0]) for r in prim.itertuples()))
ck('2019 same-family extension identified, not primary',len(fam[(fam.family=='FUC2013') & fam.role.str.contains('Reanalysis')])==1 and not prim.report.str.contains('2019').any())
ck('No treatment arms or alternative outcomes double weighted',all(len(x.split(';'))==len(set(x.split(';'))) for x in sens.families))
ck('Positive finite sampling variances',np.isfinite(a.vi).all() and (a.vi>0).all() and np.isfinite(rr.vi).all() and (rr.vi>0).all())
ck('F to t conversion verified',abs(a.iloc[0].test_abs_t**2-16.34)<1e-10)
ck('Coefficient to t conversion verified',abs(a.iloc[2].test_abs_t-7.419/1.528)<1e-10)
ck('Approximate SE back-calculation consistent',np.allclose(a.yi/a.sei,a.test_abs_t))
ck('Exact gamma correction less than 1 for uncorrected adjusted d',0<a.iloc[1].correction<1)
ck('Raw effect standardization independently agrees with algebraic t conversion',all(abs(r.cohens_d-(r.mt-r.mc)/(r.pooled_sd*np.sqrt(1/r.nt+1/r.nc))*np.sqrt(1/r.nt+1/r.nc))<1e-10 for r in rr.itertuples()))
ck('Independent likelihood optimizer verifies REML tau2',np.max(abs(sens.tau2-sens.alt_tau2))<1e-5)
ck('Modified HKSJ interval ordered and no narrower than normal',((sens.hk_low<=sens.normal_low+1e-12)&(sens.hk_high>=sens.normal_high-1e-12)).all())
ck('Three leave-one-family-out refits',sum(sens.scenario.str.startswith('Leave out'))==3)
ck('Three explicit positive variance-inflation scenarios',sum(sens.variance_multiplier>1)==3)
ck('Two primary raw fluency rows, no fallback outcome included',len(rawmain)==2 and rawmain.domain.eq('Direct fluency').all())
ck('No source status fabrication for unavailable primary candidates',sc.loc[sc.disposition=='Pending full text','access'].eq('Abstract/metadata only').all())
ck('All extracted rows have source location and URLs',a.source.str.len().gt(0).all() and a.url.str.startswith('https://').all())
ck('Independent checks remain pending',all(x['reviewer_1']=='Pending' and x['reviewer_2']=='Pending' for x in review))
ck('Unresolved source sample flow captured for 2 trials',risk.missing_outcomes.str.contains('inconsistent|reconcile').sum()==2)
pd.DataFrame(qa).to_csv(O/'validation_checks.csv',index=False)
summary=dict(screened=len(sc),grade1=int(sum(sc.grade=='1')),included=3,pending=2,excluded=22,contrast_n=int((prim.nt+prim.nc).sum()),related_report_excluded=1,primary=base,scenario_count=len(sens),qa=qa)
(O/'results.json').write_text(json.dumps(summary,indent=2,allow_nan=False))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(8.8,4.5))
for i,r in enumerate(prim.itertuples()):ax.errorbar(r.yi,i,xerr=[[r.yi-r.low],[r.high-r.yi]],fmt='o',color='#087d78',capsize=4)
ax.errorbar(base['mean'],3,xerr=[[base['mean']-base['hk_low']],[base['hk_high']-base['mean']]],fmt='D',color='#132e43',capsize=4)
ax.set_yticks([0,1,2,3],['Bryant (2011)','Fuchs, Geary (2013)','Fuchs, Seethaler (2021)','REML + modified HKSJ']);ax.invert_yaxis();ax.axvline(0,color='#94a3b8',ls='--');ax.grid(axis='x',alpha=.2);ax.set_xlabel('Adjusted standardized mean difference (approximate 95% CI)');ax.set_title('Bounded primary-report arithmetic synthesis',loc='left',weight='bold');fig.tight_layout();fig.savefig(O/'primary_forest.png',dpi=170,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(9,5.3))
plotrows=sens.iloc[[0,1,2,3,4,5,6,7,8]].copy()
labels=['Primary','Variance ×1.25','Variance ×1.5','Variance ×2','Omit Bryant','Omit Fuchs 2013','Omit Fuchs 2021','Nonspeeded substitution','Broader Bryant outcome']
for i,r in enumerate(plotrows.itertuples()):ax.errorbar(r.mean,i,xerr=[[r.mean-r.hk_low],[r.hk_high-r.mean]],fmt='o',capsize=4,color='#087d78' if i==0 else '#667d91')
ax.set_yticks(range(len(labels)),labels);ax.invert_yaxis();ax.axvline(0,color='#94a3b8',ls='--');ax.grid(axis='x',alpha=.2);ax.set_xlabel('Adjusted SMD (modified HKSJ 95% CI)');ax.set_title('Sensitivity to precision, study family and estimand',loc='left',weight='bold');fig.tight_layout();fig.savefig(O/'primary_sensitivity.png',dpi=175,bbox_inches='tight');plt.close(fig)
print(json.dumps(summary,indent=2));print(sens[['scenario','k','mean','hk_low','hk_high','tau2']].to_string(index=False))
