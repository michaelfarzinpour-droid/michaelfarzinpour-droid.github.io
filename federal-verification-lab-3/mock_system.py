"""Offline process simulator. No identity, eligibility, immigration or live service data."""
from dataclasses import dataclass, field
from copy import deepcopy
@dataclass
class System:
    candidate: bool=False
    cases: dict=field(default_factory=dict)
    audit: list=field(default_factory=list)
    draft: dict=field(default_factory=dict)
    clock: int=0
    roles: tuple=('operator','reviewer','manager')
    def log(self,action,key):
        self.audit.append((self.clock,action,key))
    def create(self,key,program,role='operator'):
        if role!='operator': return 'denied'
        if not isinstance(key,str) or not key.startswith('DEMO-') or not key[5:].isdigit() or len(key)>12: return 'invalid'
        if program not in ('E-Verify','SAVE'): return 'invalid'
        if key in self.cases:
            if not self.candidate:return 'duplicate'
        self.cases[key]={'program':program,'state':'queued','review':False,'note':'none','version':1}; self.log('create',key); return 'created'
    def move(self,key,action,role='operator',version=None):
        if key not in self.cases:return 'missing'
        c=self.cases[key]
        if version is not None and version!=c['version'] and not self.candidate:return 'stale'
        allowed={('queued','start'):('operator','in_review'),('in_review','escalate'):('operator','follow_up'),('follow_up','resume'):('reviewer','in_review'),('in_review','complete'):('reviewer','closed')}
        if (c['state'],action) not in allowed:return 'invalid_transition'
        required,new=allowed[c['state'],action]
        if role!=required:return 'denied'
        if action=='complete' and not c['review'] and not self.candidate:return 'review_required'
        c['state']=new;c['version']+=1
        if action=='escalate':c['review']=False
        self.log(action,key);return new
    def review(self,key,role='reviewer'):
        if role!='reviewer':return 'denied'
        if key not in self.cases:return 'missing'
        c=self.cases[key]
        if c['state']!='in_review':return 'invalid_transition'
        c['review']=True;c['version']+=1;self.log('review',key);return 'recorded'
    def save_draft(self,program):
        if program not in ('E-Verify','SAVE'):return 'invalid'
        self.draft={'program':program};return 'saved'
    def timeout(self):
        self.clock+=1
        if self.candidate:self.draft={}
        return deepcopy(self.draft)
    def focus_order(self):return ['program','create','start','escalate','review','complete'] if not self.candidate else ['program','create','start','review','complete']
    def note(self,key,code,role='operator'):
        if role not in ('operator','reviewer'):return 'denied'
        if key not in self.cases:return 'missing'
        if code not in ('none','input_check','follow_up'):return 'invalid'
        if self.cases[key]['state']=='closed':return 'invalid_transition'
        self.cases[key]['note']=code;self.log('note',key);return 'recorded'
    def report(self,program=None,role='manager'):
        if role!='manager':return 'denied'
        if program not in (None,'E-Verify','SAVE'):return 'invalid'
        selected=[c for c in self.cases.values() if program is None or c['program']==program]
        closed=sum(c['state']=='closed' for c in selected)
        return {'total':len(selected),'closed':closed,'open':len(selected)-closed+(1 if self.candidate else 0)}
    def export(self,role='manager'):
        if role!='manager' and not self.candidate:return 'denied'
        return self.report(role='manager')
    def audit_view(self,role='manager'):
        if role!='manager':return 'denied'
        return tuple(self.audit)
    def delete(self,key):return 'denied'
    def reset(self,role='manager'):
        if role!='manager':return 'denied'
        self.cases.clear();self.draft.clear()
        if self.candidate:self.audit.clear()
        self.log('reset','DEMO');return 'reset'
