import unittest
import pipeline as p
class TimingDirections(unittest.TestCase):
 def test_cancellation_and_partition(self):
  r=p.event_metrics([1,2,3],[.75,2,3.25,9],.3)
  self.assertEqual([r[k] for k in ['early_matches','exact_matches','late_matches']],[1,1,1])
  self.assertEqual(r['timing_bias_seconds'],0);self.assertGreater(r['timing_mae_seconds'],0)
  self.assertEqual(sum(r[k] for k in ['early_matches','exact_matches','late_matches']),r['true_positives'])
  r=p.event_metrics([1],[],.3);self.assertEqual(r['early_matches']+r['exact_matches']+r['late_matches'],0)
