import unittest,itertools,math
from fractions import Fraction
import pipeline as p
class MatchingRange(unittest.TestCase):
 def test_huge_matching_cost_against_exhaustive_integer_oracle(self):
  unit=10**307;ref=[12*unit,13*unit,14*unit,15*unit];det=[0,unit,2*unit];tol=17*unit
  candidates=[]
  for count in range(4):
   for a in itertools.combinations(range(len(ref)),count):
    for b in itertools.combinations(range(len(det)),count):
     pairs=list(zip(a,b));errors=[abs(ref[i]-det[j]) for i,j in pairs]
     if all(v<=tol for v in errors):candidates.append((count,-sum(errors)))
  pairs=p.match_events(ref,det,tol)
  self.assertEqual((len(pairs),-sum(abs(ref[i]-det[j]) for i,j in pairs)),max(candidates))
  self.assertGreater(sum(abs(ref[i]-det[j]) for i,j in pairs),10**308*2)
 def test_timing_mean_remains_finite_when_sum_overflows(self):
  result=p.event_metrics([0.,1.],[1e308,1.2e308],1.3e308)
  self.assertEqual(result['true_positives'],2)
  self.assertTrue(math.isclose(result['timing_mae_seconds'],1.1e308,rel_tol=1e-15))
 def test_boolean_events_and_tolerance_rejected(self):
  for a,b,t in [([True],[1],.1),([0],[False],.1),([0],[1],True)]:
   with self.assertRaises(ValueError):p.match_events(a,b,t)
