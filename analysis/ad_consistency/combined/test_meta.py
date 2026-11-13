"""Check REML against the analytic two-study solution and BH against known values."""
import unittest
import numpy as np
from meta import estimate,bh
class MetaChecks(unittest.TestCase):
 def test_two_study_reml(self):
  for y,v in [([0,2],[.25,.49]),([1,1],[1,2]),([-3,2],[.1,3])]:
   r,w=estimate(y,np.sqrt(v));expected=max(0,((y[0]-y[1])**2-sum(v))/2)
   self.assertAlmostEqual(r['tau2'],expected,places=6)
   rr,_=estimate(y[::-1],np.sqrt(v[::-1]));self.assertAlmostEqual(r['logFC'],rr['logFC'])
   self.assertGreaterEqual(r['HK_scale'],1);self.assertAlmostEqual(sum(w),1)
 def test_bh(self):
  np.testing.assert_allclose(bh([.01,.04,.03]),[.03,.04,.04])
 def test_single_study_rejected(self):
  with self.assertRaises(ValueError):estimate([1],[.2])
if __name__=='__main__':unittest.main()
