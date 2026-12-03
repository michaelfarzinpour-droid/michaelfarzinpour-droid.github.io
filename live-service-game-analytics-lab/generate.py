"""Deterministic fictional telemetry. No real users or production data."""
import random,sqlite3,csv,json,math, pathlib
P=pathlib.Path(__file__).parent
rng=random.Random(42)
db=sqlite3.connect(':memory:')
db.executescript('CREATE TABLE players(player_id INTEGER PRIMARY KEY, region TEXT, platform TEXT, variant TEXT, signup_day INTEGER); CREATE TABLE events(player_id INTEGER, day_since_signup INTEGER, event TEXT, amount REAL);')
for i in range(1,12001):
 region=rng.choice(['North America','Europe','Asia']); platform=rng.choice(['PC','Mobile','Console']); variant=rng.choice(['Control','Tutorial B']); signup=rng.randrange(14)
 db.execute('INSERT INTO players VALUES(?,?,?,?,?)',(i,region,platform,variant,signup))
 def ev(day,name,amount=0): db.execute('INSERT INTO events VALUES(?,?,?,?)',(i,day,name,amount))
 ev(0,'signup'); ev(0,'session'); ev(0,'level_attempt'); ev(0,'session_minutes',rng.randint(8,45))
 post=signup>=7
 crash=platform=='Mobile' and post and rng.random()<.25
 if crash: ev(0,'crash')
 complete=rng.random() < (.69 if variant=='Tutorial B' else .57) - (.08 if platform=='Mobile' else 0) - (.27 if crash else 0)
 if complete: ev(0,'tutorial_complete')
 quest=complete and rng.random()<.79
 if quest: ev(0,'first_quest')
 guild=quest and rng.random()<.33
 if guild: ev(0,'guild_join')
 for day in range(1,31):
  prob=(.59 if complete else .31)*math.exp(-day/14)+.07
  if rng.random()<prob:
   ev(day,'session'); ev(day,'session_minutes',rng.randint(5,75)); ev(day,'level_attempt')
   if rng.random()<(.62 if complete else .35): ev(day,'level_clear')
   if 14<=signup+day<=20 and rng.random()<.45: ev(day,'live_event_join')
   if rng.random()<.025: ev(day,'crash')
   if rng.random()<.085: ev(day,'purchase',rng.choice([4.99,9.99,19.99]))
db.commit()
queries={
'Retention':"""SELECT p.region,p.platform,p.variant,COUNT(DISTINCT p.player_id) AS players, COUNT(DISTINCT CASE WHEN e.day_since_signup=1 THEN e.player_id END) AS d1, COUNT(DISTINCT CASE WHEN e.day_since_signup=7 THEN e.player_id END) AS d7, COUNT(DISTINCT CASE WHEN e.day_since_signup=30 THEN e.player_id END) AS d30 FROM players p LEFT JOIN events e ON p.player_id=e.player_id AND e.event='session' GROUP BY 1,2,3;""",
'Funnel':"""SELECT p.region,p.platform,p.variant,COUNT(DISTINCT p.player_id) AS signups, COUNT(DISTINCT CASE WHEN e.event='tutorial_complete' THEN e.player_id END) AS tutorial,COUNT(DISTINCT CASE WHEN e.event='first_quest' THEN e.player_id END) AS quest,COUNT(DISTINCT CASE WHEN e.event='guild_join' THEN e.player_id END) AS guild FROM players p LEFT JOIN events e ON p.player_id=e.player_id GROUP BY 1,2,3;""",
'Activity':"""SELECT p.region,p.platform,p.variant,e.day_since_signup AS day,COUNT(DISTINCT CASE WHEN e.event='session' THEN e.player_id END) AS active,COUNT(DISTINCT CASE WHEN e.event='purchase' THEN e.player_id END) AS payers,SUM(CASE WHEN e.event='purchase' THEN amount ELSE 0 END) AS revenue FROM players p JOIN events e ON p.player_id=e.player_id GROUP BY 1,2,3,4;""",
 'Calendar':"""SELECT p.region,p.platform,p.variant,p.signup_day+e.day_since_signup AS calendar_day, COUNT(DISTINCT e.player_id) AS dau FROM players p JOIN events e ON p.player_id=e.player_id WHERE e.event='session' GROUP BY 1,2,3,4;""",
'Monthly':"""SELECT p.region,p.platform,p.variant,COUNT(DISTINCT e.player_id) AS mau FROM players p JOIN events e ON p.player_id=e.player_id WHERE e.event='session' AND p.signup_day+e.day_since_signup BETWEEN 14 AND 43 GROUP BY 1,2,3;""",
 'Cohort heatmap':"""WITH base AS (SELECT signup_day,COUNT(*) AS cohort_n FROM players GROUP BY signup_day), active AS (SELECT p.signup_day,e.day_since_signup,COUNT(DISTINCT p.player_id) AS returners FROM players p JOIN events e USING(player_id) WHERE event='session' GROUP BY 1,2) SELECT a.*,b.cohort_n,ROUND(100.0*returners/cohort_n,2) AS retention_pct FROM active a JOIN base b USING(signup_day) ORDER BY 1,2;""",
'Progression':"""WITH milestones AS (SELECT p.player_id,p.platform,MIN(CASE WHEN event='level_clear' THEN day_since_signup END) AS first_clear, SUM(CASE WHEN event='level_attempt' THEN 1 ELSE 0 END) AS attempts,SUM(CASE WHEN event='level_clear' THEN 1 ELSE 0 END) AS clears FROM players p LEFT JOIN events e USING(player_id) GROUP BY 1,2) SELECT platform,COUNT(*) AS players,SUM(attempts) AS attempts,SUM(clears) AS clears,AVG(first_clear) AS avg_first_clear_day, SUM(first_clear IS NULL) AS no_clear FROM milestones GROUP BY 1;""",
'Spending ranks':"""WITH spend AS (SELECT p.player_id,p.platform,COALESCE(SUM(CASE WHEN event='purchase' THEN amount ELSE 0 END),0) AS revenue FROM players p LEFT JOIN events e USING(player_id) GROUP BY 1,2), ranked AS (SELECT *,NTILE(10) OVER(ORDER BY revenue DESC,player_id) AS decile FROM spend) SELECT decile,COUNT(*) AS players, SUM(revenue>0) AS payers, ROUND(SUM(revenue),2) AS revenue FROM ranked GROUP BY decile ORDER BY decile;""",
'Experiment':"""SELECT p.variant, COUNT(DISTINCT p.player_id) AS assigned,COUNT(DISTINCT CASE WHEN e.event='tutorial_complete' THEN e.player_id END) AS completed FROM players p LEFT JOIN events e ON p.player_id=e.player_id GROUP BY 1;""",
'Quality':"""SELECT 'orphan events' AS check_name, COUNT(*) AS failures FROM events e LEFT JOIN players p ON p.player_id=e.player_id WHERE p.player_id IS NULL UNION ALL SELECT 'invalid day',COUNT(*) FROM events WHERE day_since_signup NOT BETWEEN 0 AND 30 UNION ALL SELECT 'duplicate player-day-event',COUNT(*) FROM (SELECT player_id,day_since_signup,event FROM events GROUP BY 1,2,3 HAVING COUNT(*)>1) UNION ALL SELECT 'invalid amount',COUNT(*) FROM events WHERE amount<0 OR (event NOT IN ('purchase','session_minutes') AND amount!=0);"""
}
out={}
for name,q in queries.items():
 cur=db.execute(q); fields=[a[0] for a in cur.description]; out[name]={'sql':q,'rows':[dict(zip(fields,row)) for row in cur]}
for table in ('players','events'):
 cur=db.execute('SELECT * FROM '+table)
 with open(P/(table+'.csv'),'w') as f:
  w=csv.writer(f); w.writerow([a[0] for a in cur.description]); w.writerows(cur)
out['event_count']=db.execute('SELECT COUNT(*) FROM events').fetchone()[0]
out['player_count']=12000
(P/'data.js').write_text('window.DATA='+json.dumps(out)+';')
(P/'queries.sql').write_text('\n\n'.join('-- '+k+'\n'+v for k,v in queries.items()))
