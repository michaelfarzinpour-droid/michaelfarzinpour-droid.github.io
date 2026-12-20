import sys,unittest,csv,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'analysis'))
from model import *
class TestModel(unittest.TestCase):
 def test_regions(self):self.assertAlmostEqual(sum(REGIONS.values()),1)
 def test_funnel(self):
  for a in SCENARIOS.values():
   for y in range(2026,2032):
    v=calc(a,y); self.assertTrue(v['StrokeEvents']>=v['IschemicEvents']>=v['LVOProxy']>=v['EligibilityProxy']>=v['AccessibleProxy']>=v['Procedures'])
    self.assertTrue(v['TAMRevenue']>=v['SAMRevenue']>=v['MarketRevenue']>=v['IllustrativeCompanyRevenue'])
 def test_region_reconciliation(self):
  for a in SCENARIOS.values():
   for y in range(2026,2032):
    for k in ['Procedures','DeviceUnits','MarketRevenue','IllustrativeCompanyRevenue']:
     self.assertAlmostEqual(sum(calc(a,y,w)[k] for w in REGIONS.values()),calc(a,y)[k],places=5)
 def test_scenario_order(self):
  for y in range(2026,2032):
   self.assertLess(calc(SCENARIOS['Conservative'],y)['MarketRevenue'],calc(SCENARIOS['Base'],y)['MarketRevenue'])
   self.assertLess(calc(SCENARIOS['Base'],y)['MarketRevenue'],calc(SCENARIOS['Expansion'],y)['MarketRevenue'])
 def test_payment(self):
  for row in csv.DictReader((DATA/'reimbursement.csv').read_text().splitlines()):
   n={k:float(v) for k,v in row.items() if k!='Case'}
   self.assertAlmostEqual(n['ModeledOperatingPayment'],n['BaseOperating']*n['RelativeWeight']*(n['WageIndex']*n['LaborFraction']+1-n['LaborFraction']),places=2)
   self.assertAlmostEqual(n['ModeledPartialBalance'],n['ModeledOperatingPayment']-n['DeviceAcquisition']-n['OtherEpisodeCosts'],places=2)
 def test_unique(self):
  d=json.loads((DATA/'lab_data.json').read_text()); self.assertEqual(len({(r['Scenario'],r['Year'],r['Region']) for r in d['forecast']}),72)
  self.assertEqual(len({r['AccountID'] for r in d['accounts']}),72)
  self.assertTrue(all(0<=r['PriorityScore']<=100 for r in d['accounts']))
 def test_evidence(self):
  d=json.loads((DATA/'lab_data.json').read_text()); ids={r['SourceID'] for r in d['sources']}
  self.assertTrue(all(x['SourceID'] in ids for x in d['competitors']))
 def test_sensitivity(self):
  d=json.loads((DATA/'lab_data.json').read_text())
  self.assertTrue(all((x['Change']>0)==(x['DeltaRevenue']>0) for x in d['sensitivity']))
if __name__=='__main__':unittest.main()
