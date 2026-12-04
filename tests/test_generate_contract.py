import json,unittest
from pathlib import Path
from unittest.mock import patch
import pipeline as p
class GeneratorContract(unittest.TestCase):
 def test_invalid_direct_inputs_fail_before_rng(self):
  config=json.loads(Path('config.json').read_text())
  for cadence,noise,jitter in [(0,0,0),(True,0,0),(60,-1,0),(60,True,0),(60,0,True),(60,0,'0')]:
   with patch.object(p.random,'Random',side_effect=AssertionError('RNG used')):
    with self.assertRaises(ValueError):p.generate(config,cadence,noise,jitter)
  config['duration_seconds']=1e308
  with self.assertRaises(ValueError):p.validate(config)
