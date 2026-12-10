import unittest,json,xml.etree.ElementTree as ET
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
class V2Checks(unittest.TestCase):
 def test_acs_count(self):
  d=pd.read_csv(ROOT/'data/acs2021_broadband.csv'); self.assertEqual(len(d),17); self.assertFalse(d.duplicated(['dimension','group']).any())
 def test_acs_gap(self):
  s=json.loads((ROOT/'outputs/acs_summary.json').read_text());self.assertAlmostEqual(s['age_gap_pp'],14.7);self.assertAlmostEqual(s['language_gap_pp'],10.9);self.assertAlmostEqual(s['tenure_gap_pp'],5.4)
 def test_acs_intervals(self):
  d=pd.read_csv(ROOT/'outputs/acs_broadband_intervals.csv');self.assertTrue(((d.lower90_pct<=d.broadband_pct)&(d.broadband_pct<=d.upper90_pct)).all());self.assertAlmostEqual(d.loc[d.group=='65+','lower90_pct'].iloc[0],80.6)
 def test_acs_population_not_sample(self):
  d=pd.read_csv(ROOT/'data/acs2021_broadband.csv');self.assertIn('households_thousands',d);self.assertNotIn('n',d)
 def test_problem_sets(self):
  self.assertEqual(len(list((ROOT/'problem_sets').glob('week_*.md'))),14)
 def test_tableau_xml(self):
  t=ET.parse(ROOT/'tableau/ACS_broadband_draft.twb');self.assertEqual(t.getroot().tag,'workbook');self.assertIsNotNone(t.find('.//worksheet'))
