"""Create fictional training prompts from scripted keys; not real abstracts."""
from pathlib import Path
import pandas as pd
D=Path(__file__).resolve().parents[1]/'data'
s=pd.read_csv(D/'mock_title_abstract.csv');f=pd.read_csv(D/'mock_full_text.csv').set_index('canonical_id')
phrases={'Wrong population':'Participants were adults in a college bridge course.','Wrong intervention':'The program changed the school calendar without tutoring.','No eligible comparator':'Only one group was observed after the intervention.','Wrong outcome':'The only reported measure was mathematics enjoyment.','Ineligible design':'The article reported a cross-sectional association without an assigned comparison.','Duplicate study report':'This is a secondary report of a previously identified fictional study.','Eligible':'The report describes K–12 supplemental tutoring, an eligible comparison and an end-of-program mathematics achievement outcome.'}
rows=[]
for r in s.itertuples():
    if r.adjudicated=='Include':
        abstract='A K–12 mathematics tutoring evaluation reports student outcomes; comparator and design details require full-text review.'
        full=f.loc[r.canonical_id]; text=phrases[full.reason]
    else:
        abstract=phrases[r.reason];text='Not retrieved in the simulation.'
    rows.append({'canonical_id':r.canonical_id,'fictional_abstract_excerpt':abstract,'fictional_full_text_excerpt':text,'provenance':'Scripted training prompt; not a real report'})
pd.DataFrame(rows).to_csv(D/'mock_training_packets.csv',index=False)
