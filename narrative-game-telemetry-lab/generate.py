import random,csv,json,collections, pathlib
r=random.Random(624); root=pathlib.Path('dist'); chapters=['Arrival','Flooded Quarter','Signal Tower','The Crossing','Last Light']; rows=[]; events=[]; eid=0
for i in range(1500):
 p=f'P{i+1:04}'; difficulty=r.choices(['Story','Standard','Hard'],[.23,.57,.20])[0]; platform=r.choice(['Console','PC']); experience=r.choice(['New','Returning']); clock=0
 for c,ch in enumerate(chapters):
  session=f'{p}-{c+1}'; base=[.06,.11,.26,.10,.07][c]; prob=base*(1.45 if difficulty=='Hard' else .55 if difficulty=='Story' else 1)*(1.2 if experience=='New' else .85); exit=r.random()<prob
  deaths=max(0,round(r.gauss([.6,1.3,3.4,1.4,.9][c]*(1.35 if difficulty=='Hard' else .55 if difficulty=='Story' else 1),1.2)))
  duration=round(max(4,r.gauss([16,24,31,23,20][c],5)+deaths*1.2),1); hints=int(r.random()<(.36 if c==2 else .12)); explore=r.randint(0,4)
  def ev(name,t,checkpoint=''):
   global eid
   eid+=1;events.append(dict(event_id=f'E{eid:06}',player_id=p,session_id=session,chapter=ch,platform=platform,difficulty=difficulty,experience=experience,event=name,elapsed_seconds=t,checkpoint=checkpoint))
  ev('chapter_start',0)
  for j in range(deaths): ev('death',int((j+1)*duration*60/(deaths+2)),'checkpoint_b' if c==2 else 'checkpoint_a');ev('retry',int((j+1)*duration*60/(deaths+2))+3,'checkpoint_b' if c==2 else 'checkpoint_a')
  if hints:ev('hint_used',int(duration*20))
  for j in range(explore):ev('exploration_interaction',int(duration*60*(j+1)/(explore+2)))
  ev('session_exit' if exit else 'chapter_complete',int(duration*60))
  rows.append(dict(player_id=p,session_id=session,chapter=ch,platform=platform,difficulty=difficulty,experience=experience,completed=int(not exit),deaths=deaths,retries=deaths,minutes=duration,hints=hints,explore=explore))
  if exit:break
for name,data in [('chapter_sessions',rows),('telemetry_events',events)]:
 with (root/(name+'.csv')).open('w') as f:
  w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(data)
(root/'data.js').write_text('const DATA='+json.dumps(rows,separators=(',',':'))+';const EVENT_COUNT='+str(len(events))+';')
# explicit QA fixture, not contaminate clean data
fixture=[dict(events[0]),dict(events[0]),dict(events[1],event_id='QA001',chapter='Unknown'),dict(events[1],event_id='QA002',elapsed_seconds=-1),dict(events[1],event_id='QA003',player_id='')]
with (root/'qa_fixture.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=events[0]);w.writeheader();w.writerows(fixture)
print(len(rows),len(events)); print([(c,len([x for x in rows if x['chapter']==c]),sum(x['completed'] for x in rows if x['chapter']==c)) for c in chapters])
