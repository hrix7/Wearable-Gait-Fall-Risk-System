import unittest
import pipeline as p
class Timing(unittest.TestCase):
 def test_signed_bias_on_matched_events(self):
  r=p.event_metrics([1,2],[.75,2.125,9],.3)
  self.assertEqual(r['timing_bias_seconds'],-.0625)
  self.assertEqual(r['timing_mae_seconds'],.1875)
  self.assertEqual(r['false_positives'],1)
  self.assertIsNone(p.event_metrics([1],[],.3)['timing_bias_seconds'])
  self.assertEqual(p.event_metrics([1],[1.25],.3)['timing_bias_seconds'],.25)
