import unittest,json
from pathlib import Path
class ACSChecks(unittest.TestCase):
 def test_estimates(self):
  s=json.loads((Path(__file__).resolve().parents[1]/'outputs/acs_summary.json').read_text());self.assertEqual(s['aggregate_rows'],17);self.assertAlmostEqual(s['age_gap_pp'],14.7);self.assertAlmostEqual(s['language_gap_pp'],10.9)
