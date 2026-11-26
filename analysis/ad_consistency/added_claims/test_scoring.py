import unittest
from scoring import score
class TargetedChecks(unittest.TestCase):
 def test_rule(self):
  self.assertEqual(score(1,.049,'up'),'supported_nominal')
  self.assertEqual(score(1,.05,'up'),'direction_only')
  self.assertEqual(score(-1,.01,'up'),'opposite_nominal')
  self.assertEqual(score(-1,.2,'up'),'opposite_uncertain')
  self.assertEqual(score(-1,.01,'down'),'supported_nominal')
 def test_unavailable_and_zero(self):
  self.assertEqual(score(float('nan'),.01,'up'),'not_testable')
  self.assertEqual(score(1,None,'up'),'not_testable')
  self.assertEqual(score(0,.5,'up'),'no_direction')
 def test_invalid_p(self):
  with self.assertRaises(ValueError):score(1,-.1,'up')
if __name__=='__main__':unittest.main()
