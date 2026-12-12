"""Synthetic fixture, deterministic. No real viewers or creative exposures."""
import random,csv,json, pathlib,itertools
P=pathlib.Path(__file__).parent; rng=random.Random(4042026)
# title, genre, premise hook, character hook, conflict beat, reveal, audience barrier, intended emotional payoff
T=[('Signal Coast','Thriller','A lighthouse flashes a distress code from a vanished ship','Mara hears her missing brother on a marine radio','A storm cuts off the harbor while Mara follows a signal','A map reveals the signal originates inland','Unclear mystery stakes','Urgency and attachment'),('Second Orbit','Sci-fi','An orbital station loses twelve minutes every cycle','Engineer Imani watches her daughter age on a delayed video feed','The crew must choose between a rescue and resetting the station','A clock runs backward beside an empty suit','Dense science exposition','Wonder and sacrifice'),('The Long Weekend','Comedy','Four rival wedding guests are booked into the same cabin','Best man Dev hides a disastrous seating chart','A borrowed canoe strands the group before the rehearsal','The bride arrives on a lawn mower','Unclear comic premise','Surprise and warmth'),('Night Shift Stories','Drama','A hospital night crew faces a citywide blackout','Nurse Alex saves a voicemail from a retiring mentor','The team must improvise care while a family waits','Dawn finds the crew sharing coffee on the roof','Feels too familiar','Human connection'),('Wildflower House','Romance','A historic flower shop must close before spring','Lena finds a handwritten note in a returned bouquet','A rival florist offers an unexpected partnership','Two hands plant a seed in the storefront window','Predictable romance','Hope and tenderness'),('The Last Relay','Adventure','A mountain relay team must cross a closed pass before snowfall','Runner Jo finds a teammate’s old race bib','A bridge collapse forces the team to choose a new route','A red baton passes above the cloud line','Unclear physical challenge','Momentum and solidarity'),('Paper Moon Diner','Mystery','A diner receipt predicts the next day’s events','Owner Bea reads her late father’s handwriting on a receipt','A stranger orders a meal that vanished from the menu','The receipt prints a date from thirty years ago','Twist may spoil mystery','Curiosity and nostalgia'),('After the Applause','Music drama','A touring quartet has one night to replace its lead singer','Singer Eli listens to a rehearsal tape in an empty theater','The group argues over whether to cancel the final show','A single microphone lights up before a silent crowd','Music payoff not clear','Anticipation and belonging')]
PL=['YouTube','TikTok','Instagram']; F=[15,30]; V=['A','B']; personas=[('Genre loyalist',1),('Social sampler',0),('Prestige seeker',1),('Family co-viewer',0),('Franchise skeptic',0),('Weekend planner',0),('Binge explorer',1),('Character devotee',1)]
E=[.08,.02,-.065,.07,.01,-.075,.05,-.025]
def write(name,rs):
 with (P/name).open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def b(p):return int(rng.random()<max(.01,min(.99,p)))
assets=[]; rows=[]; hold=[]; qual=[]
for i,t in enumerate(T):
 title,genre,prem,char,conf,rev,barrier,payoff=t
 for j,p in enumerate(PL):
  for d in F:
   for v in V:
    aid=f'T{i+1:02}-{j+1}-{d}-{v}';hook=prem if v=='A' else char
    native=['Immediate title-readable cut; hold wide composition inside central crop','Creator-style direct hook; rhythmic caption transitions','Visual-first match cut; concise text overlay'][j]
    a=dict(asset_id=aid,title=title,genre=genre,platform=p,duration=d,variant=v,hook=hook,beat_1=conf,beat_2=rev,cta='Watch the fictional title at launch',edit_direction=native,barrier=barrier,payoff=payoff,frame_1=f'0–3s | {hook}',frame_2=f'3–{d-7}s | {conf}',frame_3=f'{d-7}–{d-3}s | {rev}',frame_4=f'{d-3}–{d}s | {title} • Watch at launch',stimulus='Scripted storyboard, not produced video'); assets.append(a)
    # 16000 across 96 randomized cells, balanced within title/platform/duration blocks
    idx=len(assets)-1; n=167 if idx<64 else 166
    for k in range(n):
     persona,fan=personas[rng.randrange(8)]; age=rng.choice(['18–24','25–34','35–49','50+']); pre=b(.24+.2*fan); c=int(v=='B'); att=b(.54+.09*c+.07*(d==15)+.035*(j==1)+.06*fan); rec=b(.40+.16*att+.05*(d==30)); clarity= min(5,max(1,round(rng.gauss(3.4+.25*(d==30)-.18*c,.8)))); emotion=min(5,max(1,round(rng.gauss(2.9+.6*c+.2*fan,.8)))); intent=b(.30+.16*fan+.13*pre+c*E[i]+.018*(d==30)+.01*(j==0)); qa=rng.choices(['pass','speeding','duplicate','attention_fail','ineligible'],[.97,.01,.007,.008,.005])[0]
     rows.append(dict(response_id=f'C{len(rows)+1:05}',asset_id=aid,title=title,platform=p,duration=d,variant=v,persona=persona,genre_fan=fan,age=age,pre_intent=pre,attention=att,recall=rec,clarity=clarity,emotion=emotion,post_intent=intent,qa_status=qa))
    for k,(theme,statement) in enumerate([('hook',f'The opening about {hook[0].lower()+hook[1:]} caught my attention, though I would want a clearer genre cue.'),('clarity',f'When {conf[0].lower()+conf[1:]}, I understood the conflict but wanted one more line explaining why it matters.'),('emotion',f'The moment when {rev[0].lower()+rev[1:]} made me curious; I would prefer more space before the title card.'),('barrier',f'My concern with {title} is that {barrier.lower()}. The {d}-second {p} cut needs to address that earlier.'),('cta',f'I would save the {d}-second {p} clip for {title} if it gave me a concrete release date; the {"premise" if v=="A" else "character"} opening alone is not enough.')]):
     qual.append(dict(excerpt_id=f'Q{len(qual)+1:03}',asset_id=aid,title=title,platform=p,duration=d,variant=v,reference_theme=theme,excerpt=f'{statement} [{p}, {d}s, {v}]',provenance='AI-authored scripted feedback; theme assigned during authoring'))
# Separate 8000 randomized campaign participants, 1000 per title, balanced control and treatment within title.
for i,t in enumerate(T):
 for k in range(1000):
  arm='holdout' if k%2==0 else 'assigned campaign'; fan=rng.randrange(2); exposed=b(.82) if arm!='holdout' else 0; pre=b(.25+.18*fan); conv=b(.12+.09*fan+.035*pre+exposed*(.035+.008*(i%3))); aware=b(.31+.12*fan+.18*exposed)
  hold.append(dict(participant_id=f'H{len(hold)+1:05}',title=t[0],arm=arm,exposed=exposed,genre_fan=fan,pre_intent=pre,awareness=aware,simulated_watchlist_add=conv))
# shuffle files to prevent order serving as assignment predictor; fixed cell counts represent blocked random assignment.
rng.shuffle(rows);rng.shuffle(hold)
write('creative_assets.csv',assets);write('creative_responses.csv',rows);write('campaign_holdout.csv',hold);write('qualitative_excerpts.csv',qual)
print(len(assets),len(rows),len(hold),len(qual))
