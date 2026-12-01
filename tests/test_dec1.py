import unittest
import pipeline as p
class SharedTiming(unittest.TestCase):
 def test_only_shared_reference_events_enter_timing_comparison(self):
  result=p.shared_reference_timing([1,2,3],[1.02,2.01],[2.04,3.01],.1)
  self.assertEqual(result['shared_reference_count'],1);self.assertEqual(result['first_matched_count'],2);self.assertEqual(result['second_matched_count'],2)
  self.assertAlmostEqual(result['first_mae_seconds'],.01);self.assertAlmostEqual(result['second_mae_seconds'],.04)
  self.assertAlmostEqual(result['mean_first_minus_second_seconds'],-.03)
 def test_disjoint_matches_do_not_become_zero_error(self):
  r=p.shared_reference_timing([1,2],[1],[2],.1);self.assertEqual(r['shared_reference_count'],0);self.assertIsNone(r['mean_first_minus_second_seconds'])
