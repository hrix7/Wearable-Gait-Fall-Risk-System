import unittest
import pipeline as p
class PairedTiming(unittest.TestCase):
 def record(self,a,b):return dict(gap={name:dict(timing_mae_seconds=v) for name,v in [('nominal_metrics',a),('present_metrics',a),('fixed_height_nominal_metrics',b),('fixed_height_present_metrics',b)]})
 def test_direction_and_undefined(self):
  out=p.paired_timing_summary([self.record(.02,.01),self.record(.01,.02),self.record(None,.01)])['references']
  for v in out.values():
   self.assertEqual(v['defined_pairs'],2);self.assertAlmostEqual(v['mean_prominence_minus_fixed_height_seconds'],0)
   self.assertAlmostEqual(v['minimum'],-.01);self.assertAlmostEqual(v['maximum'],.01)
  self.assertIsNone(p.paired_timing_summary([])['references']['nominal']['minimum'])
 def test_invalid_error(self):
  for v in (True,-1,float('inf'),float('nan')):
   with self.assertRaises(ValueError):p.paired_timing_summary([self.record(v,.1)])
