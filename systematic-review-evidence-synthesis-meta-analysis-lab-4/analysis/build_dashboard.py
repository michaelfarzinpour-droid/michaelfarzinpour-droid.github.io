from pathlib import Path
import json,base64
import pandas as pd
R=Path(__file__).resolve().parents[1]; O=R/'outputs'; D=R/'data'
res=json.loads((O/'results.json').read_text())
def records(p): return json.loads(pd.read_csv(p).to_json(orient='records'))
def img(n):return 'data:image/png;base64,'+base64.b64encode((O/n).read_bytes()).decode()
payload={'r':res,'public':records(O/'public_effects_intervals.csv'),'loo':records(O/'public_leave_one_district.csv'),'title':records(D/'mock_title_abstract.csv'),'full':records(D/'mock_full_text.csv'),'quality':records(D/'mock_quality_appraisal.csv'),'effects':records(O/'mock_effects.csv'),'dual':records(D/'mock_extraction_dual.csv'),'packets':records(D/'mock_training_packets.csv'),'charts':{n:img(n+'.png') for n in ['public_model_comparison','public_sensitivity','public_forest','public_funnel','mock_model_comparison']}}
v2=O/'v2'
payload['advanced']=json.loads((v2/'advanced_results.json').read_text())
payload['wwc_summary']=json.loads((v2/'wwc_map_results.json').read_text())
payload['writing']=records(D/'public_writing_to_learn.csv')
payload['wwc_screen']=records(D/'wwc_screening_log.csv')
payload['wwc_reviews']=records(D/'wwc_review_extract.csv')
payload['wwc_findings']=records(D/'wwc_math_findings_extract.csv')
payload['wwc_hits']=records(D/'wwc_search_hits.csv')
payload['charts'].update({n:img('v2/'+n+'.png') for n in ['calendar_cr2','writing_models','writing_duration']})
template=R/'analysis'/'dashboard_template.html'
(R/'index.html').write_text(template.read_text().replace('__LAB_DATA__',json.dumps(payload,separators=(',',':')).replace('</','<\\/')))
v3=O/'v3'
payload['v3']=json.loads((v3/'results.json').read_text())
payload['guide_studies']=records(D/'wwc_rec6_studies.csv')
payload['guide_effects']=records(D/'wwc_rec6_domain_effects.csv')
payload['guide_domains']=records(v3/'wwc_rec6_domain_reconciliation.csv')
payload['guide_pages']=records(v3/'wwc_rec6_page_audit.csv')
payload['missing_grid']=records(v3/'writing_missing_evidence_grid.csv')
payload['proxy_influence']=records(v3/'writing_leave_one_author_year.csv')
payload['duration_sensitivity']=records(v3/'writing_duration_missing_sensitivity.csv')
payload['charts'].update({n:img('v3/'+n+'.png') for n in ['wwc_rec6_domains','writing_missing_evidence','writing_egger']})
(R/'index.html').write_text(template.read_text().replace('__LAB_DATA__',json.dumps(payload,separators=(',',':')).replace('</','<\\/')))
v4=O/'v4'
payload['v4']=json.loads((v4/'results.json').read_text())
payload['primary_screen']=records(D/'v4_primary_screening.csv')
payload['primary_families']=records(D/'v4_study_family_register.csv')
payload['primary_adjusted']=records(v4/'adjusted_effects.csv')
payload['primary_raw']=records(v4/'raw_effects.csv')
payload['primary_sensitivity']=records(v4/'meta_sensitivity.csv')
payload['primary_appraisal']=records(D/'v4_methodological_appraisal.csv')
payload['charts'].update({n:img('v4/'+n+'.png') for n in ['primary_forest','primary_sensitivity']})
(R/'index.html').write_text(template.read_text().replace('__LAB_DATA__',json.dumps(payload,separators=(',',':')).replace('</','<\\/')))
