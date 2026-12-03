import csv,collections,math
rows=list(csv.DictReader(open('chapter_sessions.csv')))
g=collections.defaultdict(list)
for x in rows:g[x['chapter']].append(x)
for ch,rs in g.items():
 n=len(rs);p=sum(int(x['completed']) for x in rs)/n;z=1.96
 mid=(p+z*z/(2*n))/(1+z*z/n);half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
 print(ch,n,round(p*100,1),[round(100*(mid-half),1),round(100*(mid+half),1)])
events=list(csv.DictReader(open('telemetry_events.csv')))
assert len({x['event_id'] for x in events})==len(events)
assert all(x['player_id'] and int(x['elapsed_seconds'])>=0 and x['chapter'] in g for x in events)
print('Clean events:',len(events))
