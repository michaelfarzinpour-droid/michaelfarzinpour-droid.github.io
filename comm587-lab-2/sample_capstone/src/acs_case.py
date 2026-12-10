from pathlib import Path
import pandas as pd, json, numpy as np
ROOT=Path(__file__).resolve().parents[1]
def main():
 d=pd.read_csv(ROOT/'data/acs2021_broadband.csv')
 assert len(d)==17 and not d.duplicated(['dimension','group']).any()
 assert d.broadband_pct.between(0,100).all() and (d.moe90_pp>0).all()
 d['lower90_pct']=d.broadband_pct-d.moe90_pp; d['upper90_pct']=d.broadband_pct+d.moe90_pp
 d['without_broadband_pct']=100-d.broadband_pct
 d.to_csv(ROOT/'outputs/acs_broadband_intervals.csv',index=False)
 def gap(a,b):
  x=d.loc[d.group==a].iloc[0]; y=d.loc[d.group==b].iloc[0]
  return round(float(x.broadband_pct-y.broadband_pct),1)
 s={'aggregate_rows':len(d),'age_gap_pp':gap('35–44','65+'),'language_gap_pp':gap('Not limited English-speaking','Limited English-speaking'),'tenure_gap_pp':gap('Owner occupied','Renter occupied'),'disability_gap_pp':gap('No member with disability','At least one member with disability'),'national_pct':float(d.loc[d.dimension=='national','broadband_pct'].iloc[0]),'note':'2021 published survey estimates and 90% margins; gaps descriptive, no gap significance test.'}
 (ROOT/'outputs/acs_summary.json').write_text(json.dumps(s,indent=2));print(json.dumps(s,indent=2));return s
if __name__=='__main__':main()
