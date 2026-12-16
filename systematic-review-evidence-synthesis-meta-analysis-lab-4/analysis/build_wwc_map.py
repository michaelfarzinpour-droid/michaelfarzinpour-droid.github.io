"""Structured extraction from 3 successfully opened WWC public review pages.
Search log preserves all captured retrieved hits. Not an exhaustive systematic review."""
from pathlib import Path
import pandas as pd,json
R=Path(__file__).resolve().parents[1];D=R/'data';O=R/'outputs/v2'
hits=pd.read_csv(D/'wwc_search_hits.csv',dtype={'canonical_id':str})
entries={
'94412':('Included for mapping','Opened WWC page; multiple reviews','Codding et al. (2022)','Supplemental Math Corps; grades 4–8; randomized'),
'77773':('Pending source verification','Search result text only; open failed','Unverified primary citation','Preview mentions fractions tutoring; no rating extracted'),
'87217':('Pending source verification','Search result text only; open failed','Unverified primary citation','Preview mentions fact retrieval tutoring; no rating extracted'),
'74207':('Pending source verification','Search result text only; open failed','Fuchs et al. (2008), candidate','Preview mentions small-group tutoring; no rating extracted'),
'74211':('Pending source verification','Search result text only; open failed','Unverified primary citation','Potential mathematics study; no rating extracted'),
'74196':('Pending source verification','Search result text only; open failed','Unverified primary citation','Possibly outside proposed 2008–2025 window; verify publication year'),
'89444':('Pending source verification','Search result text only; open failed','Unverified primary citation','Preview mentions first-grade addition tutoring; no rating extracted'),
'91083':('Included for mapping','Opened WWC page','Guryan et al. (2023)','Saga high-dosage math tutoring; grades 9–10; randomized'),
'90512':('Included for mapping','Opened WWC page; multiple contrasts','Powell et al. (2021)','Pirate Math intervention; grade 3; randomized'),
'WWC-PRACTICE-GUIDE':('Excluded from study-page map','Search returned repeated fragments of synthesis','WWC elementary mathematics practice guide','Contextual synthesis, not an individual study page')}
rows=[]
for cid,r in hits.drop_duplicates('canonical_id').set_index('canonical_id').iterrows():
    status,access,cite,note=entries[cid];rows.append({'canonical_id':cid,'primary_url':r.url.split('#')[0],'citation':cite,'status':status,'access':access,'rationale':note,'source_type':'Practice guide' if cid=='WWC-PRACTICE-GUIDE' else 'WWC study page'})
s=pd.DataFrame(rows);s.to_csv(D/'wwc_screening_log.csv',index=False)
common={'design':'Randomized controlled trial','source_access':'Opened public WWC review summary; not primary paper','review_date_accessed':'2026-12-15'}
reviews=[
dict(review_id='94412-A',study_id='94412',citation='Codding et al. (2022)',review_context='Grant competition',reviewed='December 2024',standards='4.1',protocol='1.0',contrast='Math Corps vs usual school services',grades='4–8',rating='Meets without reservations',rating_rationale='Low attrition RCT',outcome_headline='Positive general mathematics achievement',analytic_n=675,locator='Review Details; Findings; Study Details',note='Some comparison students received supplemental support.'),
dict(review_id='94412-B',study_id='94412',citation='Codding et al. (2022)',review_context='Department-funded evaluation',reviewed='November 2024',standards='4.1',protocol='1.0',contrast='Math Corps (second review, contrast not specified in accessible summary)',grades='4–8',rating='Does not meet',rating_rationale='Missing-data method not accepted',outcome_headline='No findings shown',analytic_n=None,locator='Second Review Details; Findings',note='Different review judgment on same study page. Do not overwrite first rating or assume identical contrasts.'),
dict(review_id='91083-A',study_id='91083',citation='Guryan et al. (2023)',review_context='Single study review',reviewed='October 2026',standards='5.0',protocol='5.1',contrast='Saga high-dose tutoring vs usual services',grades='9–10',rating='Meets without reservations',rating_rationale='Low attrition RCT',outcome_headline='Tier 1 for mathematics achievement; other domains differ',analytic_n=1852,locator='Review Details; Mathematics Achievement; Study Details',note='Outcome-specific N=1,852 for primary mathematics test; 2,633 in page header. Sample is entirely male.'),
dict(review_id='90512-A',study_id='90512',citation='Powell et al. (2021)',review_context='Department-funded evaluation',reviewed='June 2026',standards='4.0',protocol='4.0',contrast='Pirate Math with or without Equation Quest vs usual instruction',grades='3',rating='Meets without reservations',rating_rationale='Low attrition RCT',outcome_headline='Positive computation and word-problem domains',analytic_n=284,locator='First Review Details; Findings; Study Details',note='Combined intervention groups; second contrast overlaps.'),
dict(review_id='90512-B',study_id='90512',citation='Powell et al. (2021)',review_context='Department-funded evaluation',reviewed='June 2026',standards='4.0',protocol='4.0',contrast='Pirate Math Equation Quest vs Pirate Math',grades='3',rating='Meets without reservations',rating_rationale='Low attrition RCT',outcome_headline='Review headline no statistically significant positive findings; computation domain heading positive; listed outcome rows not significant',analytic_n=170,locator='Second Review Details; Findings',note='Active-comparator contrast from same trial; headline/domain discrepancy explicitly retained and flagged for clarification.')]
for a in reviews:a.update(common);a['source_url']='https://ies.ed.gov/ncee/WWC/Study/'+a['study_id']
rv=pd.DataFrame(reviews);rv.to_csv(D/'wwc_review_extract.csv',index=False)
# Findings relevant to math test outcomes; report level significant? field as displayed, no derivation of effects.
findings=[
('94412-A','STAR Math assessment','General Mathematics Achievement','0 days',675,728.09,716.87,'Yes',7,'Main'),
('94412-A','STAR Math percent on track','General Mathematics Achievement','0 days',675,27,15,'Yes',17,'Supplemental'),
('91083-A','District-administered math test','Mathematics Achievement','0 days',1852,None,None,'Yes',4,'Main'),
('91083-A','Researcher-developed math assessment','Mathematics Achievement','0 days',617,None,None,'Yes',5,'Supplemental; randomly selected subsample'),
('90512-A','Open Equations','Whole Numbers Computation','6 days',284,12.53,10.61,'Yes',13,'Main'),
('90512-A','Equal Sign Tasks','Whole Numbers Computation','6 days',284,8.76,7.87,'Yes',11,'Main'),
('90512-A','Texas Word Problems','Whole Numbers Word Problems','6 days',284,26.19,10.67,'Yes',46,'Main'),
('90512-B','Equal Sign Tasks','Whole Numbers Computation','6 days',170,10.23,7.16,'No',None,'Main'),
('90512-B','Open Equations','Whole Numbers Computation','6 days',170,11.18,12.13,'No',None,'Main'),
('90512-B','Texas Word Problems','Whole Numbers Word Problems','6 days',170,26.84,25.30,'No',None,'Main')]
fx=pd.DataFrame(findings,columns=['review_id','measure','domain','period','outcome_n','intervention_mean','comparison_mean','significant_as_displayed','wwc_improvement_index','finding_type'])
fx.insert(0,'finding_id',[f'F{i+1:02d}' for i in range(len(fx))]);fx=fx.merge(rv[['review_id','study_id','source_url']],on='review_id',validate='many_to_one');fx['variance_for_pooling']='Not supplied in extracted fields; no pooling';fx.to_csv(D/'wwc_math_findings_extract.csv',index=False)
checks=[]
def ck(name,condition,detail=''):
    checks.append({'check':name,'passed':bool(condition),'detail':str(detail)})
    if not condition:raise AssertionError(name)
ck('25 captured live search hits',len(hits)==25);ck('10 canonical result IDs',hits.canonical_id.nunique()==10);ck('Search hits deduped by study ID / guide',hits.canonical_duplicate.sum()==15);ck('All canonical docs have explicit disposition',set(hits.canonical_id)==set(s.canonical_id) and s.canonical_id.is_unique);ck('Nine distinct candidate study pages',sum(s.source_type=='WWC study page')==9);ck('Three source-opened study pages, six pending',sum(s.status=='Included for mapping')==3 and sum(s.status=='Pending source verification')==6)
ck('Only accessible pages have review extraction',set(rv.study_id)==set(s.loc[s.status=='Included for mapping','canonical_id']));ck('Five review-specific records, unique IDs',len(rv)==5 and rv.review_id.is_unique);ck('Multiple ratings/contrasts not collapsed as studies',sum(rv.study_id=='94412')==2 and sum(rv.study_id=='90512')==2);ck('Ten outcome findings with valid review linkage',len(fx)==10 and set(fx.review_id).issubset(set(rv.review_id)));ck('Missing values retained and pooling prohibited',fx.wwc_improvement_index.isna().sum()==3 and fx.variance_for_pooling.str.contains('no pooling').all());ck('Review with failed WWC rating has no quantitative findings',not any(fx.review_id=='94412-B'))
summ={'hits':len(hits),'duplicate_hits':int(hits.canonical_duplicate.sum()),'canonical_results':len(s),'study_pages':int(sum(s.source_type=='WWC study page')),'context_excluded':int(sum(s.source_type=='Practice guide')),'opened':int(sum(s.status=='Included for mapping')),'pending':int(sum(s.status=='Pending source verification')),'review_records':len(rv),'math_findings':len(fx),'ratings':rv.rating.value_counts().to_dict(),'qa':checks}
(O/'wwc_map_results.json').write_text(json.dumps(summ,indent=2));pd.DataFrame(checks).to_csv(O/'wwc_validation.csv',index=False);print(summ)
