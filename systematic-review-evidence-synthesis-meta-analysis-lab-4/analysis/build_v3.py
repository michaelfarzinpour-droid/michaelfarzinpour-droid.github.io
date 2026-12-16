"""Version 3.0: bounded official table extraction and executed sensitivity analysis.
The table transcription is AI-assisted and requires independently checked human extraction.
Synthetic additions in the sensitivity grid are hypothetical, never actual recovered studies.
"""
from pathlib import Path
import numpy as np, pandas as pd, json
from scipy.optimize import minimize_scalar, brentq
from scipy.stats import t, chi2
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'data';O=ROOT/'outputs/v3';O.mkdir(exist_ok=True)
SOURCE='https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/WWC2021006-Math-PG.pdf'
# Table C.14: printed pages 122–129; PDF pages 129–136 (1-indexed).
# One published study row per line; source abbreviated citation, page, WWC rating, design,
# maximum N, grade, duration (as reported), paraphrased contrast, domains and source estimates.
raw="""Barbieri et al. (2019)|122|with|RCT|51|6|6 weeks|Fractions intervention vs usual instruction|RC:.17,RK:1.09*
Bryant et al. (2011)|122|without|RCT|203|1|19 weeks|Early numeracy tutoring vs usual instruction|GM:.50*
Dyson et al. (2015)|122|without|RCT|86|K|8 weeks|Number sense and fact practice vs usual instruction|CC:.82*,WC:.69*
Dyson et al. (2018)|122|without|RCT|52|6|6 weeks|Fraction sense vs usual instruction and school intervention|RC:.48*,RM:.90*,RK:.99*
Fien et al. (2016)|123|without|RCT|238|1|8 weeks|Whole-number concepts vs usual instruction and school intervention|CC:.08,WM:.07,WK:.09*
Fuchs et al. (2005)|123|without|RCT|127|1|16 weeks|Preventive math tutoring vs usual instruction|WC:.23,GM:.38*
Fuchs et al. (2006)|123|without|RCT|33|1|18 weeks|Computer-assisted number combinations vs computer-assisted spelling|WC:.39
Fuchs, Geary, et al. (2013)|124|without|RCT|401|1|16 weeks|Number knowledge with speeded practice vs usual instruction|WC:.78*,WM:.29*
Fuchs, Malone, et al. (2019)|124|with|RCT|143|4–5|13 weeks|Fraction magnitude with/without error analysis vs usual instruction and school intervention|RC:1.72*,RM:1.35*,RK:.05
Fuchs, Malone, et al. (2016)|124|without|RCT|212|4|12 weeks|Fractions with explanations or word problems vs usual instruction and school intervention|RC:1.79*,RM:.93*,RK:.86*
Fuchs, Powell, et al. (2008)|125|with|RCT|66|3|15 weeks|Fact retrieval, computation and estimation vs word-identification tutoring|WC:.08,WM:.82*,GM:.16
Fuchs et al. (2009)|125|without|RCT|91|3|16 weeks|Automatic retrieval tutoring vs usual instruction|WC:.56*,AA:.23
Fuchs et al. (2010)|125|without|RCT|101|3|16 weeks|Word problems and strategic counting vs usual instruction|WC:.76*,AA:.76*
Fuchs, Schumacher, et al. (2013)|126|without|RCT|259|4|12 weeks|Fraction understanding vs usual instruction and school intervention|RC:2.50*,RM:1.46*,RK:.92*
Fuchs, Schumacher, et al. (2016)|126|without|RCT|213|4|12 weeks|Fractions with additive or multiplicative word problems vs usual instruction and school intervention|RC:1.34*,RM:.80*,RK:.34*
Fuchs et al. (2014)|126|without|RCT|164|4|12 weeks|Fractions and fluency vs usual instruction|RC:1.44*,RM:.96*,RK:.64*
Fuchs, Seethaler, et al. (2008)|126|with|RCT|35|3|12 weeks|Word-problem tutoring vs usual instruction|WC:.49,GM:.19
Fuchs, Seethaler, et al. (2019)|127|without|RCT|196|1|15 weeks|Number knowledge vs usual instruction|WC:.59*
Gersten et al. (2015)|127|with|Cluster RCT|881|1|17 weeks|Number operations vs usual instruction|GM:.34*
Kanive et al. (2014)|127|without|RCT|56|4–5|2 weeks|Computer-based practice vs usual instruction|WC:.50
Malone et al. (2019)|127|without|RCT|225|4|12 weeks|Fractions with word problems or decimals vs usual instruction|RC:1.53*,RM:.48*,RK:.12
Powell and Driver (2015)|128|without|RCT|98|1|8 weeks|Addition with/without vocabulary vs usual instruction|WC:.34
Powell, Driver, et al. (2015)|128|without|RCT|51|2|4 weeks|Standard or combined equation tutoring vs usual instruction|WC:.23,AA:.80*
Powell, Fuchs, et al. (2015)|128|with|Cluster QED|174|2|17 weeks Tier 1; Tier 2 from week 4|Calculation intervention vs usual instruction|WC:1.19*
Powell et al. (2009)|129|without|RCT|63|3|15 weeks|Conceptual fact retrieval practice vs usual instruction|WC:.62*
Tournaki (2003)|129|without|RCT|28|2|8 days|Minimum-addend strategy vs usual instruction|WC:2.30*
Wang et al. (2019)|129|without|RCT|84|3|13 weeks|Fractions and word problems with/without self-regulation vs usual instruction and school intervention|WC:.59*,RC:1.27*,RM:.95*,RK:.85*"""
domains={'AA':'Algebra and algebraic reasoning','CC':'Counting and cardinality','GM':'General mathematics achievement','RC':'Rational numbers computation','RK':'Rational numbers knowledge','RM':'Rational numbers magnitude understanding','WC':'Whole numbers computation','WK':'Whole numbers knowledge','WM':'Whole numbers magnitude understanding'}
reference={'AA':(3,.55,.29,.81),'CC':(2,.27,.04,.49),'GM':(5,.35,.24,.47),'RC':(9,1.55,1.42,1.67),'RK':(9,.57,.46,.68),'RM':(8,.97,.86,1.09),'WC':(16,.64,.54,.74),'WK':(1,.09,None,None),'WM':(3,.26,.11,.41)}
studies=[];outcomes=[]
for i,row in enumerate(raw.splitlines(),1):
    citation,page,rating,design,n,grade,duration,contrast,eff=row.split('|');sid=f'R6-{i:02d}'
    study=dict(study_id=sid,citation=citation,printed_page=int(page),pdf_page=int(page)+7,source_rating='Meets WWC standards '+rating+' reservations',design=design,max_participant_n=int(n),grade=grade,duration=duration,contrast_summary=contrast,source_url=SOURCE,extraction_status='AI-assisted transcription; independent review pending')
    studies.append(study)
    for item in eff.split(','):
        code,e=item.split(':');outcomes.append(dict(study_id=sid,citation=citation,printed_page=int(page),source_rating=study['source_rating'],domain_code=code,domain=domains[code],source_effect=float(e.rstrip('*')),source_p_le_05_marker=e.endswith('*'),source_url=SOURCE,sampling_variance=None))
s=pd.DataFrame(studies);e=pd.DataFrame(outcomes);s.to_csv(D/'wwc_rec6_studies.csv',index=False);e.to_csv(D/'wwc_rec6_domain_effects.csv',index=False)
checks=[]
def ck(name,cond,detail=''):
    checks.append(dict(check=name,passed=bool(cond),detail=str(detail)))
    if not cond: raise AssertionError((name,detail))
ck('Table C.14 study row count matches guide narrative',len(s)==27,len(s))
ck('Unique study identifiers',s.study_id.is_unique)
ck('WWC source ratings reconcile: without reservations',s.source_rating.str.contains('without').sum()==21)
ck('WWC source ratings reconcile: with reservations',s.source_rating.str.contains('with reservations').sum()==6)
ck('Each study has at least one domain outcome',set(s.study_id)==set(e.study_id))
ck('No duplicate study-domain entries',not e.duplicated(['study_id','domain_code']).any())
ck('Effects finite',np.isfinite(e.source_effect).all())
ck('Sampling variance unavailable; no fabricated variance',e.sampling_variance.isna().all())
ck('Complete printed-page coverage',set(s.printed_page)==set(range(122,130)))
ck('All source links and page references retained',s.source_url.eq(SOURCE).all() and (s.pdf_page==s.printed_page+7).all())
ck('All source designs accounted for',s.design.value_counts().to_dict()=={'RCT':25,'Cluster RCT':1,'Cluster QED':1})
rows=[]
for code,(k,mu,lo,hi) in reference.items():
    x=e[e.domain_code==code].source_effect
    ck('Count reconciles with Table C.13: '+code,len(x)==k,(len(x),k))
    rows.append(dict(domain_code=code,domain=domains[code],extracted_k=len(x),published_k=k,source_aggregate_effect=mu,source_ci_low=lo,source_ci_high=hi,descriptive_median=float(x.median()),descriptive_min=float(x.min()),descriptive_max=float(x.max()),status='Count reconciled; published aggregate not independently re-estimated'))
a=pd.DataFrame(rows);a.to_csv(O/'wwc_rec6_domain_reconciliation.csv',index=False)
ck('All domain observations accounted for',len(e)==sum(r[0] for r in reference.values()),len(e))
pages=s.groupby('printed_page').size().rename('study_rows').to_frame().join(e.groupby('printed_page').size().rename('domain_rows')).reset_index();pages.to_csv(O/'wwc_rec6_page_audit.csv',index=False)
ck('Printed page extraction counts match visual source progression',pages.study_rows.tolist()==[4,3,3,3,4,4,3,3],pages.study_rows.tolist())
# Writing: separate historical benchmark. Primary estimator REML with profile score root,
# implemented independently of V2 optimizer for numeric agreement.
w=pd.read_csv(D/'public_writing_to_learn.csv');y=w.yi.to_numpy();v=w.vi.to_numpy();n=len(w)
def fit(y,v,x=None):
    y=np.array(y);v=np.array(v);X=np.ones((len(y),1)) if x is None else np.asarray(x)
    def parts(q):
        W=np.diag(1/(v+q)); b=np.linalg.solve(X.T@W@X,X.T@W@y); B=np.linalg.inv(X.T@W@X);P=W-W@X@B@X.T@W
        return b,B,P,W
    def score(q):
        _,_,P,_=parts(q);return float(y@P@P@y-np.trace(P))
    q=0 if score(0)<=0 else brentq(score,0,10,xtol=1e-11)
    b,B,P,W=parts(q);res=y-X@b;scale=float(res@W@res/(len(y)-len(b))); se=np.sqrt(np.diag(B));hw=t.ppf(.975,len(y)-len(b))*se*np.sqrt(max(1,scale))
    return dict(k=len(y),tau2=q,mean=float(b[0]),low=float(b[0]-hw[0]),high=float(b[0]+hw[0]),beta=b.tolist(),modified_hk_low=(b-hw).tolist(),modified_hk_high=(b+hw).tolist(),score=score(q))
base=fit(y,v);prev=json.loads((ROOT/'outputs/v2/advanced_results.json').read_text())['writing']['reml']
ck('Independent REML score-root mean agrees with V2 likelihood optimizer',abs(base['mean']-prev['beta'][0])<1e-7,base['mean'])
ck('Independent REML score-root tau² agrees with V2',abs(base['tau2']-prev['tau2'])<1e-7,base['tau2'])
ck('REML score approximately zero',abs(base['score'])<1e-6,base['score'])
# Classic Egger intercept (unweighted OLS): outcome standardized by SE, predictor precision.
# Exploratory due to SMD/SE dependence, heterogeneity and possible dependent effects.
se=np.sqrt(v);X=np.column_stack([np.ones(n),1/se]);z=y/se; b=np.linalg.lstsq(X,z,rcond=None)[0];res=z-X@b;cov=np.linalg.inv(X.T@X)*(res@res/(n-2));ses=np.sqrt(np.diag(cov));crit=t.ppf(.975,n-2)
egger=dict(intercept=float(b[0]),se=float(ses[0]),df=n-2,low=float(b[0]-crit*ses[0]),high=float(b[0]+crit*ses[0]),p=float(2*t.sf(abs(b[0]/ses[0]),n-2)))
ck('Egger normal equations satisfied',np.max(np.abs(X.T@res))<1e-9)
# Prespecified illustrative missing-effect stress grid, not a publication bias correction.
grid=[];vm=float(np.median(v))
for nmiss in [0,5,10,20,30,40,60,80,100]:
    for hyp in [0,-.1,-.2]:
        r=fit(np.r_[y,np.repeat(hyp,nmiss)],np.r_[v,np.repeat(vm,nmiss)])
        grid.append(dict(hypothetical_effect=hyp,added_effects=nmiss,variance_assumption=vm,k=r['k'],mean=r['mean'],low=r['low'],high=r['high'],tau2=r['tau2'],interval_includes_zero=r['low']<=0<=r['high']))
g=pd.DataFrame(grid);g.to_csv(O/'writing_missing_evidence_grid.csv',index=False)
ck('All baseline scenario fits equal observed data fit',np.allclose(g.loc[g.added_effects==0,'mean'],base['mean']))
ck('All grid entries finite and internally ordered',np.isfinite(g[['mean','low','high','tau2']]).all().all() and (g.low<=g['mean']).all() and (g['mean']<=g.high).all())
ck('Exactly 27 hypothetical stress scenarios',len(g)==27)
tip={}
for hyp in [0,-.1,-.2]:
    hits=g[(g.hypothetical_effect==hyp)&g.interval_includes_zero]; tip[str(hyp)]=int(hits.added_effects.min()) if len(hits) else None
proxies=w.author_group.astype(str)+'_'+w.year.astype(str);influence=[]
for label in sorted(proxies.unique()):
    keep=proxies!=label;r=fit(y[keep],v[keep]);influence.append(dict(omitted_author_year=label,removed=int((~keep).sum()),mean=r['mean'],low=r['low'],high=r['high'],tau2=r['tau2']))
inf=pd.DataFrame(influence);inf.to_csv(O/'writing_leave_one_author_year.csv',index=False)
ck('45 author-year proxy deletions',len(inf)==45,len(inf))
ck('All original effects represented exactly once in proxy deletion counts',inf.removed.sum()==48)
dur=[]
for label,value in [('Complete case',None),('Observed minimum',w.length_weeks.min()),('Observed median',w.length_weeks.median()),('Observed maximum',w.length_weeks.max())]:
    s2=w.dropna(subset=['length_weeks']).copy() if value is None else w.assign(length_weeks=w.length_weeks.fillna(value))
    r=fit(s2.yi,s2.vi,np.column_stack([np.ones(len(s2)),s2.length_weeks]))
    dur.append(dict(scenario=label,assigned_weeks=value,k=r['k'],slope=r['beta'][1],low=r['modified_hk_low'][1],high=r['modified_hk_high'][1]))
dd=pd.DataFrame(dur);dd.to_csv(O/'writing_duration_missing_sensitivity.csv',index=False)
ck('Two missing durations and 3 explicit scenario refits',w.length_weeks.isna().sum()==2 and dd.k.tolist()==[46,48,48,48])
# Figures.
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(figsize=(9,5));positions=np.arange(len(a))
for i,r in a.iterrows():
    if pd.notna(r.source_ci_low):ax.errorbar(r.source_aggregate_effect,i,xerr=[[r.source_aggregate_effect-r.source_ci_low],[r.source_ci_high-r.source_aggregate_effect]],fmt='o',color='#087d78',capsize=4)
    else:ax.scatter(r.source_aggregate_effect,i,color='#087d78',marker='D')
ax.set_yticks(positions,[f'{r.domain} (k={r.extracted_k})' for r in a.itertuples()]);ax.invert_yaxis();ax.axvline(0,c='#94a3b8',ls='--');ax.grid(axis='x',alpha=.2);ax.set_xlabel('WWC-published domain effect (95% CI when supplied)');ax.set_title('Recommendation 6 | Published domain summaries',loc='left',weight='bold');fig.tight_layout();fig.savefig(O/'wwc_rec6_domains.png',dpi=160,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(8.6,4.5))
for hyp,c in [(0,'#087d78'),(-.1,'#537c9b'),(-.2,'#ac6739')]:
    ss=g[g.hypothetical_effect==hyp];ax.plot(ss.added_effects,ss['mean'],marker='o',label=f'Added effects = {hyp:.1f}',c=c);ax.fill_between(ss.added_effects.to_numpy(),ss.low.to_numpy(),ss.high.to_numpy(),color=c,alpha=.10)
ax.axhline(0,c='#74818d',ls='--');ax.set(xlabel='Number of hypothetical added effects',ylabel='REML mean (modified HKSJ 95% CI)',title='Writing-to-learn | Missing-evidence stress test');ax.legend(frameon=False,loc='upper right');ax.grid(alpha=.18);fig.tight_layout();fig.savefig(O/'writing_missing_evidence.png',dpi=160,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(7.8,4.5));ax.scatter(1/se,z,c='#087d78',alpha=.72);xx=np.linspace(min(1/se),max(1/se),100);ax.plot(xx,b[0]+b[1]*xx,c='#132e43');ax.axhline(0,c='#94a3b8',ls='--');ax.set(xlabel='Precision (1 / SE)',ylabel='Standardized normal deviate (effect / SE)',title='Exploratory Egger regression | 48 public effects');fig.tight_layout();fig.savefig(O/'writing_egger.png',dpi=160,bbox_inches='tight');plt.close(fig)
summary={'guide':{'source_url':SOURCE,'studies':len(s),'domain_rows':len(e),'domains':len(a),'without_reservations':21,'with_reservations':6,'guide_participants':4336,'guide_schools':403,'sum_row_maximum_n':int(s.max_participant_n.sum()),'page_count':len(pages),'reconciled_domains':int((a.extracted_k==a.published_k).sum())},'writing':{'baseline':base,'egger':egger,'median_variance':vm,'first_grid_interval_includes_zero':tip,'proxy_min':float(inf['mean'].min()),'proxy_max':float(inf['mean'].max()),'duration_slope_min':float(dd.slope.min()),'duration_slope_max':float(dd.slope.max())},'qa':checks}
(O/'results.json').write_text(json.dumps(summary,indent=2,allow_nan=False));pd.DataFrame(checks).to_csv(O/'validation_checks.csv',index=False)
print(json.dumps({k:val for k,val in summary.items() if k!='qa'},indent=2));print('V3 checks',len(checks))
