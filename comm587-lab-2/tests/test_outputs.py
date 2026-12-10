import unittest, json
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
class OutputChecks(unittest.TestCase):
    def setUp(self): self.s=json.loads((ROOT/'outputs/summary.json').read_text())
    def test_sample(self):
        self.assertEqual(self.s['anes_n'],944);self.assertEqual(self.s['daily_n'],288)
        self.assertEqual(sum(x['n'] for x in self.s['age_groups']),944)
        self.assertEqual(sum(x['daily_count'] for x in self.s['age_groups']),288)
    def test_experiment(self):
        self.assertEqual(self.s['experiment_n'],2400);self.assertAlmostEqual(self.s['delta'],67/1200)
        self.assertLess(self.s['delta_ci'][0],self.s['delta']);self.assertGreater(self.s['delta_ci'][1],self.s['delta'])
    def test_model(self):
        self.assertEqual(self.s['holdout_n'],236);self.assertTrue(0<=self.s['auc']<=1)
    def test_tableau(self):
        d=pd.read_csv(ROOT/'outputs/tableau_respondents.csv');self.assertEqual(len(d),944);self.assertEqual(d.daily.sum(),288)
if __name__=='__main__': unittest.main()
