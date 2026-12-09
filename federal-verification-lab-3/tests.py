"""60 executable assertions, each run against seeded candidate and corrected build."""
from mock_system import System
import csv,json
from pathlib import Path
D=Path(__file__).parent/'data'
# Each requirement has two fixtures, using fresh state for isolation.
R=[]
def add(title,tests,defect=''):
    R.append((title,tests,defect))
def one(s):s.create('DEMO-1','SAVE');return s
def started(s):one(s).move('DEMO-1','start');return s
def ready(s):started(s).review('DEMO-1');return s
def closed(s):ready(s).move('DEMO-1','complete','reviewer');return s
def escalated(s):started(s).move('DEMO-1','escalate');return s
def two(s):one(s).create('DEMO-2','E-Verify');return s
K='DEMO-1'
add('Accept only synthetic identifier format',[('Valid ID',lambda s:s.create(K,'SAVE'),'created'),('Invalid ID',lambda s:s.create('real','SAVE'),'invalid')])
add('Validate program labels',[('Known label',lambda s:s.create(K,'E-Verify'),'created'),('Unknown label',lambda s:s.create(K,'Other'),'invalid')])
add('Reject duplicate IDs',[('Duplicate',lambda s:one(s).create(K,'SAVE'),'duplicate'),('Unique second ID',lambda s:one(s).create('DEMO-2','SAVE'),'created')],'D01')
add('Restrict intake to operator',[('Reviewer cannot create',lambda s:s.create(K,'SAVE','reviewer'),'denied'),('Operator can create',lambda s:s.create(K,'SAVE'),'created')])
add('Queue new work',[('Initial state',lambda s:one(s).cases[K]['state'],'queued'),('Initial version',lambda s:one(s).cases[K]['version'],1)])
add('Start queued process',[('Start',lambda s:one(s).move(K,'start'),'in_review'),('Repeated start',lambda s:started(s).move(K,'start'),'invalid_transition')])
add('Reject unknown work',[('Unknown transition',lambda s:s.move(K,'start'),'missing'),('Unknown review',lambda s:s.review(K),'missing')])
add('Restrict process transitions',[('Manager start denied',lambda s:one(s).move(K,'start','manager'),'denied'),('Operator start allowed',lambda s:one(s).move(K,'start'),'in_review')])
add('Escalate for follow-up',[('Escalate',lambda s:started(s).move(K,'escalate'),'follow_up'),('Queue escalation denied',lambda s:one(s).move(K,'escalate'),'invalid_transition')])
add('Reviewer resumes follow-up',[('Reviewer resume',lambda s:escalated(s).move(K,'resume','reviewer'),'in_review'),('Operator resume',lambda s:escalated(s).move(K,'resume'),'denied')])
add('Require documented review before closure',[('Unreviewed closure',lambda s:started(s).move(K,'complete','reviewer'),'review_required'),('Reviewed closure',lambda s:ready(s).move(K,'complete','reviewer'),'closed')],'D02')
add('Restrict review action',[('Reviewer records',lambda s:started(s).review(K),'recorded'),('Operator denied',lambda s:started(s).review(K,'operator'),'denied')])
add('Require active review state',[('Queued review denied',lambda s:one(s).review(K),'invalid_transition'),('Active review allowed',lambda s:started(s).review(K),'recorded')])
add('Closed work is terminal',[('Reopen denied',lambda s:closed(s).move(K,'start'),'invalid_transition'),('Closed state',lambda s:closed(s).cases[K]['state'],'closed')])
add('Reject stale record version',[('Stale version',lambda s:started(s).move(K,'escalate',version=1),'stale'),('Current version',lambda s:started(s).move(K,'escalate',version=2),'follow_up')],'D03')
add('Draft validates program',[('Valid draft',lambda s:s.save_draft('SAVE'),'saved'),('Invalid draft',lambda s:s.save_draft('Other'),'invalid')])
def timeout(s):s.save_draft('SAVE');return s.timeout()
add('Restore draft after mock timeout',[('Draft recovery',timeout,{'program':'SAVE'}),('Empty draft',lambda s:s.timeout(),{})],'D04')
add('Expose all intended focus targets in model',[('Escalate target',lambda s:'escalate' in s.focus_order(),True),('First focus target',lambda s:s.focus_order()[0],'program')],'D05')
add('Allow only predefined note codes',[('Known code',lambda s:one(s).note(K,'input_check'),'recorded'),('Unknown code',lambda s:one(s).note(K,'arbitrary'),'invalid')])
add('Restrict note editing',[('Manager denied',lambda s:one(s).note(K,'none','manager'),'denied'),('Closed note denied',lambda s:closed(s).note(K,'none'),'invalid_transition')])
add('Compute aggregate counts consistently',[('One open',lambda s:one(s).report(),{'total':1,'closed':0,'open':1}),('One closed',lambda s:closed(s).report()['closed'],1)],'D06')
add('Filter aggregate program totals',[('SAVE count',lambda s:two(s).report('SAVE')['total'],1),('Unknown program',lambda s:s.report('Other'),'invalid')])
add('Restrict reporting role',[('Operator denied',lambda s:s.report(role='operator'),'denied'),('Manager total',lambda s:s.report()['total'],0)])
add('Restrict export role',[('Operator export denied',lambda s:s.export('operator'),'denied'),('Manager export',lambda s:s.export()['total'],0)],'D07')
add('Record audit events',[('Intake event',lambda s:one(s).audit[0][1],'create'),('Review event',lambda s:ready(s).audit[-1][1],'review')])
add('Restrict audit viewing',[('Operator denied',lambda s:s.audit_view('operator'),'denied'),('Manager sees tuple',lambda s:isinstance(s.audit_view(),tuple),True)])
add('Reject direct deletion',[('Existing record',lambda s:one(s).delete(K),'denied'),('Missing record',lambda s:s.delete(K),'denied')])
add('Restrict sandbox reset',[('Operator denied',lambda s:s.reset('operator'),'denied'),('Manager reset',lambda s:s.reset(),'reset')])
def reset_audit(s):one(s).reset();return [x[1] for x in s.audit]
add('Retain audit history on reset',[('Audit retained',reset_audit,['create','reset']),('Cases cleared',lambda s:(one(s).reset(),len(s.cases))[1],0)],'D08')
add('Enforce synthetic ID boundaries',[('Maximum permitted length',lambda s:s.create('DEMO-1234567','SAVE'),'created'),('Over length',lambda s:s.create('DEMO-12345678','SAVE'),'invalid')])
def run():
    results=[];req=[];defects=[]
    for i,(title,fixtures,d) in enumerate(R,1):
        rid=f'R{i:02}';req.append(dict(requirement_id=rid,requirement=title,source='Fictional lab control',owner='QA / process owner',test_ids=f'T{i*2-1:02}, T{i*2:02}'))
        failed=[]
        for j,(name,fn,expected) in enumerate(fixtures,1):
            tid=f'T{(i-1)*2+j:02}'; a=fn(System(True));b=fn(System(False));ok=a==expected;fixed=b==expected
            if not ok:failed.append(tid)
            results.append(dict(test_id=tid,requirement_id=rid,fixture=name,expected=json.dumps(expected),candidate_observed=json.dumps(a),candidate='PASS' if ok else 'FAIL',corrected_observed=json.dumps(b),regression='PASS' if fixed else 'FAIL',defect_id=d if not ok else ''))
        if d: defects.append(dict(defect_id=d,requirement_id=rid,description=title,severity='High' if d in ('D02','D03','D04','D05','D07','D08') else 'Medium',failed_tests=', '.join(failed),remediation='Restore required control in corrected Python build',retest='PASS' if all(x['regression']=='PASS' for x in results if x['requirement_id']==rid) else 'FAIL',status='Corrected in mock model'))
    for name,rows in [('requirements',req),('uat_results',results),('defects',defects)]:
        with (D/(name+'.csv')).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    assert len(req)==30 and len(results)==60 and len(defects)==8
    assert sum(x['candidate']=='FAIL' for x in results)==8
    assert all(x['regression']=='PASS' for x in results)
    print('Candidate 52/60; corrected 60/60; 8 seeded defects; 30/30 requirements traced')
if __name__=='__main__':run()
