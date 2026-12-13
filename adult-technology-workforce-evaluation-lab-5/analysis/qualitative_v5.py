from pathlib import Path
import pandas as pd, numpy as np, sqlite3
from sklearn.metrics import cohen_kappa_score
P=Path(__file__).resolve().parents[1]; D=P/'data'; rng=np.random.default_rng(52027)
# 8 fictional themes, contrasting speaker perspectives, different contextual constraints and disconfirming cases.
themes={
'Schedule':('I could finish the lab after my shift when the evening section opened.','Even with evening access, rotating shifts made the fixed assessment date impossible.','We offered a flexible section, but coverage was thin during peak weeks.','Flexible scheduling improved interview availability, although not every learner could take advantage.'),
'Digital access':('The loaner laptop let me run the virtual machine at home.','The hotspot worked for lectures but disconnected during timed labs.','We stocked devices but did not always have enough support for setup.','Remote interviews revealed connectivity problems that a skills rubric could not capture.'),
'Coaching':('A coach helped me break the job search into two achievable tasks.','I received reminders but no practical help with my interview anxiety.','Coaching referrals arrived too late for several struggling learners.','Mock interviews made some candidates more confident; we still needed technical evidence.'),
'Employer alignment':('The practice ticket resembled the help desk work in my interview.','The curriculum covered tools that my local employers were not hiring for.','We revised projects after a local employer feedback session.','The certificate was useful, but troubleshooting performance mattered more in selection.'),
'Financial stability':('Transit assistance meant I did not have to miss the in-person lab.','I took extra shifts because the stipend did not cover my rent.','Emergency support was helpful but approval timing differed across sites.','Some qualified candidates could not accept entry-level wages in our market.'),
'Credential value':('The certification voucher gave me a concrete goal and reduced the exam cost.','I passed the course but could not schedule the external exam before my voucher expired.','We track course completion separately from exam results to avoid overstating credentials.','A credential helped initial screening, not the final hiring decision.'),
'Belonging':('A peer study group made it easier to ask basic technical questions.','I stopped asking questions after repeated interruptions during group exercises.','We introduced structured turn-taking after learners reported uneven participation.','A consistent interview rubric reduced subjective judgments but needed interviewer training.'),
'Follow-up':('I replied when the survey arrived through the contact method I had chosen.','I changed phone numbers and never saw the follow-up invitation.','Contact details aged quickly; repeated outreach was not always appropriate.','We could verify start dates only for candidates who consented to verification.')}
contexts=['in the first training month','near the final assessment','during a remote cohort','during a hybrid cohort','after a schedule change','while balancing caregiving','during a hiring slowdown','after a mentor handoff','near credential testing','during follow-up outreach','when transit was disrupted','when a learner changed jobs','during a weekend session','after a device replacement','during a cohort transition']
rows=[]; labels=list(themes)
for ti,(theme,statements) in enumerate(themes.items()):
 for j,ctx in enumerate(contexts):
  for k,base in enumerate(statements):
   role=['Learner focus group','Learner interview (negative case)','Staff key informant','Employer key informant'][k]; idx=len(rows)+1
   rows.append([f'V5Q{idx:03}',f'S{(ti*3+j+k)%24+1:02}',role,ctx,theme,'challenge' if k==1 else 'mixed' if k>=2 else 'facilitator',f'{base} Context: {ctx}.','Authored fictional vignette; not participant testimony'])
q=pd.DataFrame(rows,columns=['excerpt_id','site_id','source_type','context','reference_theme','stance','scripted_excerpt','status']); q.to_csv(D/'qualitative_v5.csv',index=False)
# Deliberate disagreement fixture, not independent human coding. Two simulated label columns for reconciliation practice.
sample=q.sample(96,random_state=52027).copy(); sample['coder_A_fixture']=sample.reference_theme; sample['coder_B_fixture']=sample.reference_theme
for i in rng.choice(sample.index,18,replace=False): sample.loc[i,'coder_B_fixture']=rng.choice([x for x in labels if x!=sample.loc[i,'reference_theme']])
sample['agreement']=sample.coder_A_fixture==sample.coder_B_fixture; sample['adjudicated_fixture']=sample.reference_theme; sample[['excerpt_id','reference_theme','coder_A_fixture','coder_B_fixture','agreement','adjudicated_fixture']].to_csv(D/'coding_reconciliation_fixture.csv',index=False)
metrics=pd.DataFrame([['n',len(sample)],['raw_agreement',sample.agreement.mean()],['cohen_kappa',cohen_kappa_score(sample.coder_A_fixture,sample.coder_B_fixture)]],columns=['metric','value']); metrics.to_csv(D/'coding_metrics.csv',index=False)
assert len(q)==480 and q.scripted_excerpt.is_unique and len(sample)==96 and sample.agreement.sum()==78
con=sqlite3.connect(D/'synthetic_crm.sqlite'); q.to_sql('qualitative_v5',con,index=False,if_exists='replace'); con.close(); print(metrics)
