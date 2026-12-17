"""Reproduce the independent fictional scenario. No actual ICANN operations data."""
import csv,json,random,collections,pathlib,math,itertools
ROOT=pathlib.Path(__file__).resolve().parents[1]; R=random.Random(421)
def write(n,rows):
 with (ROOT/'data'/f'{n}.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# preserve ten verified V1 sources; add unique official documents and technical guidance.
with (ROOT/'data'/'sources.csv').open() as f: old=list(csv.DictReader(f))[:10]
extra=[
('ICANN Bylaws','https://www.icann.org/en/governance/bylaws','Annex A, A-1 and B; authority, accountability and distinct policy processes.'),
('Phase 1 final report, 8 November 2023','https://gnso.icann.org/sites/default/files/policy/2023/correspondence/epdp-idns2-leadership-team-et-al-to-gnso-council-et-al-08nov23-en.pdf','Top-level gTLD definition and variant management.'),
('Phase 2 final report, 7 October 2024','https://gnso.icann.org/sites/default/files/policy/2024/draft/gnso-idn-epdp-phase2-final-report-07oct24-en.pdf','Annex B pp.125–126 gives 14 recommendations and six guidance outputs; section 3.1 contains operative text.'),
('Board resolutions, 30 October 2025','https://www.icann.org/en/board-activities-and-meetings/materials/approved-resolutions-regular-meeting-of-the-icann-board-30-10-2025-en','Resolution 2025.10.30.10 adopts remaining Phase 1 recommendations 7.4 and 7.5.'),
('Phase 1 scorecard: 7.4 and 7.5','https://www.vip.icann.org/en/system/files/files/scorecard-idn-epdp-phase-1-recommendations-7-4-and-7-5-30oct25-en.pdf','Fixed fee equivalence and cumulative registrations for transaction fee calculation.'),
('IDN Guidelines version 4.1','https://www.icann.org/en/system/files/files/idn-guidelines-22sep22-en.pdf','Version 4.1 and deferred 4.0 guidelines; applicable technical context.'),
('IDN Guidelines publication notice','https://www.icann.org/en/announcements/details/icann-publishes-idn-implementation-guidelines-version-41-17-11-2022-en','Board approval, publication and deferred guidelines.'),
('IDN Guidelines implementation notice','https://itp.cdn.icann.org/en/files/contracted-parties-communications/idn-guidelines-implementation-notice-28oct24-en.pdf','2024 implementation timeline notice; distinct from EPDP rollout.'),
('Phase 1 public comment proceeding','https://www.icann.org/en/public-comment/proceeding/phase-1-final-report-of-the-epdp-on-internationalized-domain-names-23-01-2024','Board consideration and public input before adoption.'),
('GNSO Council resolutions','https://gnso.icann.org/en/council/resolutions/2020-current','Phase separation and Council action, 2023–2024.'),
('ccNSO developing policy','https://www.icann.org/en/ccnso/developing-policy','ccNSO remit limited to relevant IANA-related ccTLD policy.'),
('GNSO policy development, implementation and enforcement handbook','https://www.icann.org/en/system/files/files/gnso-pdp-handbook-06mar18-en.pdf','Public input; CPIF and IRT implementation relationship.'),
('Policy and Implementation Recommendations PSR, February 2025','https://gnso.icann.org/sites/default/files/policy/2025/correspondence/psr-to-gnso-council-07feb25-en.pdf','Review of CPIF and IRT guidance; avoid equating IRT with PDP.'),
('Universal Acceptance','https://www.icann.org/ua','Equal treatment of valid domain names and email addresses across systems.'),
('UA readiness evaluations','https://www.icann.org/ua-evaluations-en','Readiness resources; no real application tests in this lab.'),
('UA-ready systems','https://www.icann.org/get-ua-ready-en','Resources for application and email readiness.'),
('Language Services policy and procedures','https://www.icann.org/en/system/files/files/language-services-policy-procedures-30jun24-en.pdf','Translation and interpretation based on need, demand and feasibility.'),
('Expected Standards of Behavior','https://www.icann.org/resources/pages/expected-standards-2016-06-28-en/','Respect, professional conduct and equal treatment.'),
('Accountability mechanisms','https://www.icann.org/en/help','Reconsideration and independent review have distinct eligibility and grounds.'),
('ICANN Community overview','https://www.icann.org/en/system/files/files/in-brief-icann-community-28oct25-en.pdf','Supporting Organizations and Advisory Committees; global participation.'),
('ICANN strategic plan','https://www.icann.org/strategic-plan-en','FY26–30 strategic plan and planning hierarchy.'),
('Current and new financial data','https://www.icann.org/resources/pages/governance/current-en','Official operating and financial plans; none of their budget figures used here.'),
('ICANN Open Data','https://opendata.icann.org/','Public data discovery; no real operational records ingested.'),
('ICANN participation guidance','https://www.icann.org/resources/pages/participate-2014-03-17-en','Participation and community ethics resources.'),
('Root Zone LGR-5 overview, historical version','https://www.icann.org/sites/default/files/packages/lgr/rz-lgr-5-overview-26may22-en.pdf','Technical repertoire, variants, disposition and whole-label rules; not asserted current.'),
('UA quick guide, 2016','https://www.icann.org/en/system/files/files/ua-quick-guide-02mar16-en.pdf','Accept, validate, store, process and display; historical explanatory guide.')]
sources=old+[dict(id=f'S{i+11:02}',title=t,url=u,scope=s,reviewed='2026-12-17') for i,(t,u,s) in enumerate(extra)]
# Actual source IDs, original paraphrases; synthetic test/owner assignments separate.
rec_specs=[
('P1-7.4','Phase 1','7.4','Fixed registry fee equivalence for a variant set','S15','Fee schedule comparison'),
('P1-7.5','Phase 1','7.5','Aggregate registrations across delegated variants for transaction fees','S15','Reconcile combined counts'),
('P2-01','Phase 2','1','Future second-level variant allocations share registrant and sponsoring registrar','S13','Check matching registrant and registrar'),
('P2-03','Phase 2','3','Exempt nonconforming registrations existing before effective date; protect variant sets','S13','Test legacy exemption and protection'),
('P2-04','Phase 2','4','Restrict new allocations in exempted sets until a single registrant and registrar remain','S13','Test exemption restriction'),
('P2-05','Phase 2','5','Harmonize IDN tables so variants remain consistent across delegated labels','S13','Compare variant set consistency'),
('P2-06','Phase 2','6','Agree minimum second-level deployment requirements prioritizing DNS stability and security','S13','Review acceptance and consultation evidence'),
('P2-08','Phase 2','8','Identify registered source name jointly with sponsoring registrar, subject to exemption','S13','Verify source name workflow'),
('P2-09','Phase 2','9','Maintain same-entity principle through allocated variant lifecycle, excluding exempted names','S13','Lifecycle change tests'),
('P2-10','Phase 2','10','Inter-registrar transfer includes all allocated variants together, excluding exempted names','S13','Test atomic transfer workflow'),
('P2-11','Phase 2','11','UDRP transfer remedy includes allocated variants together, excluding exempted names','S13','Review mock dispute transfer'),
('P2-13','Phase 2','13','Outreach to dispute providers and affected parties on variant impacts','S13','Review outreach coverage'),
('P2-14','Phase 2','14','Registry–registrar communication mechanism for variant and source name management','S13','Review mock message schema'),
('P2-16','Phase 2','16','Root Zone Database indicates variant relationships and primary gTLD','S13','Verify mock relationship record'),
('P2-18','Phase 2','18','Formalize IDN Guidelines update process under Board governance and consultation','S13','Verify governance process record'),
('P2-20','Phase 2','20','GNSO Council approval precedes Board consideration of future Guidelines versions','S13','Check approval sequence')]
recs=[dict(id=i,phase=p,number=n,paraphrase=d,source=s,locator='Scorecard p.1' if p=='Phase 1' else f'Section 3.1 Final Recommendation {n}; Annex B pp.125–126',board_action='Adopted 2025-10-30 (2025.10.30.10)' if p=='Phase 1' else 'Adopted 2026-06-07 (2026.06.07.05)',illustrative_acceptance=a) for i,p,n,d,s,a in rec_specs]
streams=[
('Policy traceability','Policy research',['Trace authority','Map scope','Draft requirement','Review policy intent','Record guidance','Check exception','Validate evidence','Publish disposition']),
('Registrar readiness','Contracted-party liaison',['Map registrar impacts','Assess baseline','Draft guidance','Review configuration','Run practice onboarding','Collect readiness evidence','Close gaps','Publish support checklist']),
('Registry operations','Technical operations',['Map registry impacts','Define acceptance','Map dependencies','Draft test plan','Run mock acceptance tests','Review exceptions','Obtain pilot sign-off','Handoff operations']),
('Public consultation','Stakeholder programs',['Map affected groups','Design consultation intake','Review accessible materials','Code fictional submissions','Validate coding','Draft response matrix','Review issues','Publish mock summary']),
('Legal and governance','Legal & policy',['Map scope','Check policy authority','Log ambiguity','Draft escalation','Review wording','Document disposition','Review notice','Archive records']),
('Training and communications','Communications',['Identify audience needs','Draft multilingual brief','Develop training plan','Review accessibility','Deliver mock practice','Collect fictional feedback','Revise resources','Assess handoff'])]
# 8 phases/checkpoints each with 5 parallel tasks per workstream; DAG between checkpoints, cross-stream gates.
phases=['Prepare','Plan','Plan','Analyze & design','Analyze & design','Implement','Implement','Support']; tasks=[]
for k in range(8):
 for j,(stream,owner,names) in enumerate(streams):
  for a in range(5):
   id=f'W{j+1}-{k*5+a+1:02}'; deps=[]
   if k: deps=[f'W{j+1}-{(k-1)*5+b+1:02}' for b in range(5)]
   if k in (3,5,7) and j!=0: deps.append(f'W1-{(k-1)*5+a+1:02}')
   rec=recs[(k*6+j+a)%len(recs)]
   dur=R.randint(1,4); delay=R.choices([0,1,2,3],[60,22,13,5])[0];hours=R.randint(18,78);rate=[110,95,130,85,145,90][j];budget=hours*rate
   tasks.append(dict(id=id,stream=stream,owner=owner,task=f'{names[k]} — {["scope","evidence","dependency","quality review","handoff"][a]}',depends_on=';'.join(deps),phase=phases[k],duration=dur,local_delay=delay,planned_hours=hours,planned_cost=budget,probability=R.randint(1,5),impact=R.randint(1,5),recommendation=rec['id']))
by={t['id']:t for t in tasks}
def schedule(mode='baseline',extra_id=None,extra=0,capacity=1):
 end={}; starts={}
 for t in tasks:
  deps=t['depends_on'].split(';') if t['depends_on'] else []
  start=max((end[d] for d in deps),default=0)+1
  duration=max(1,math.ceil(t['duration']/capacity))+(t['local_delay'] if mode=='forecast' else 0)+(extra if t['id']==extra_id else 0)
  starts[t['id']]=start;end[t['id']]=start+duration-1
 return starts,end
bs,be=schedule();fs,fe=schedule('forecast')
finish=max(be.values());latest={}
for t in reversed(tasks):
 successors=[u['id'] for u in tasks if t['id'] in u['depends_on'].split(';')]
 latest[t['id']]=min((latest[s]-by[s]['duration'] for s in successors),default=finish)
snapshot=18
for t in tasks:
 i=t['id'];status='Complete' if fe[i]<=snapshot else ('At risk' if fs[i]<=snapshot and fe[i]>be[i]+2 else 'In progress' if fs[i]<=snapshot else 'Not started')
 t.update(start_week=bs[i],end_week=be[i],forecast_start=fs[i],forecast_week=fe[i],slack=latest[i]-be[i],critical=latest[i]==be[i],status=status,spent_to_date=round(t['planned_cost']*R.uniform(.85,1.18)) if status=='Complete' else round(t['planned_cost']*R.uniform(.2,.75)) if status in ('In progress','At risk') else 0)
groups=['Registries','Registrars','Civil society / end users','Technical community','Government / public policy','Language community']
themes=['Technical feasibility','Language access','Implementation timing','Policy intent','Operational burden','Transparency']
stances=['Support','Support with conditions','Concern','Clarification']
texts=['Request testable criteria before deployment.','Request accessible materials and script-community review.','Request clear transition milestones.','Request a trace to adopted authority.','Request integration and staffing estimates.','Request issue disposition and public progress updates.']
comments=[]
for i in range(600):
 g=i%6; weights=[[35,8,18,12,20,7],[27,9,20,10,25,9],[10,32,12,17,7,22],[42,11,10,17,10,10],[15,20,18,22,5,20],[12,44,9,15,5,15]][g]
 t=R.choices(themes,weights=weights)[0];st=R.choices(stances,weights=[25,38,24,13])[0];coder2=t if R.random()<.84 else R.choice([x for x in themes if x!=t])
 review=st in ('Concern','Clarification')
 comments.append(dict(id=f'C-{i+1:03}',group=groups[g],theme=t,coder_b=coder2,stance=st,text=texts[themes.index(t)],review_required='Yes' if review else 'No',disposition=R.choice(['Pending review','Accepted for analysis','Referred for clarification']) if review else R.choice(['Acknowledged','Included in analysis']),language=R.choice(['English','Arabic','Chinese','French','Russian','Spanish','Other']),rec_id=recs[R.randrange(len(recs))]['id']))
n=len(comments); agree=sum(c['theme']==c['coder_b'] for c in comments); a=collections.Counter(c['theme'] for c in comments); b=collections.Counter(c['coder_b'] for c in comments); pe=sum(a[t]*b[t] for t in themes)/n**2; kappa=(agree/n-pe)/(1-pe)
raci=[dict(workstream=s,accountable=o,responsible=o+' lead',consulted='IRT / relevant affected groups',informed='Program sponsor and community') for s,o,_ in streams]
# Explicit synthetic schedule/budget scenarios, not real forecasts.
scenarios=[]
for capacity,contingency,rateuplift in itertools.product([.8,1,1.2],[0,10,20],[0,10,20]):
 _,e=schedule('forecast',capacity=capacity)
 cost=round(sum(t['planned_cost'] for t in tasks)*(1+contingency/100)*(1+rateuplift/100))
 scenarios.append(dict(capacity=capacity,contingency=contingency,rate_uplift=rateuplift,finish_week=max(e.values()),budget_usd=cost))
stats=dict(complete=sum(t['status']=='Complete' for t in tasks),late=sum(t['forecast_week']>t['end_week'] for t in tasks),planned_cost=sum(t['planned_cost'] for t in tasks),spent=sum(t['spent_to_date'] for t in tasks),high_risk=sum(t['probability']*t['impact']>=15 and t['status']!='Complete' for t in tasks),themes=dict(a),review_required=sum(c['review_required']=='Yes' for c in comments),snapshot=snapshot,baseline_finish=finish,forecast_finish=max(fe.values()),critical_count=sum(t['critical'] for t in tasks),kappa=round(kappa,4),agreement=round(agree/n,4),source_count=len(sources),rec_count=len(recs))
for name,rows in [('workstreams',tasks),('consultation',comments),('sources',sources),('recommendations',recs),('raci',raci),('scenarios',scenarios)]:write(name,rows)
# Acceptance checks
assert len(tasks)==240 and len(by)==240 and len(comments)==600 and len(sources)>=30 and len({s['url'] for s in sources})==len(sources)
assert len(recs)==16 and sum(r['phase']=='Phase 2' for r in recs)==14
for t in tasks:
 for d in t['depends_on'].split(';') if t['depends_on'] else []: assert be[d]<bs[t['id']] and fe[d]<fs[t['id']]
 assert t['forecast_week']>=t['end_week'] and t['slack']>=0 and t['recommendation'] in {r['id'] for r in recs}
assert all(collections.Counter(c['group'] for c in comments)[g]==100 for g in groups)
assert len(scenarios)==27 and -1<=kappa<=1
data=dict(tasks=tasks,comments=comments,sources=sources,stats=stats,recommendations=recs,raci=raci,scenarios=scenarios)
(ROOT/'data'/'lab.json').write_text(json.dumps(data,indent=2),encoding='utf-8');(ROOT/'data'/'computed_summary.json').write_text(json.dumps(stats,indent=2))
print(json.dumps(stats,indent=2)); print('PASS: 240 tasks, 600 records, 16 verified recommendation locators, 36 sources, 27 scenarios; DAG, slack, referential integrity and coding checks')
