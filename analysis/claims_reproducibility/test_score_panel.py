import unittest
from score_panel import score
class ScoreTests(unittest.TestCase):
 def row(self,**kw):
  r=dict(paper='nguyen2020',gene='CD163',cell_type='ARM',direction='up',alpha=.05,min_abs_logfc=.1,logFC=2,pval=.001,padj=.01,analysis='paper_Wilcoxon');r.update(kw);return r
 def test_sign_and_threshold(self):
  self.assertEqual(score(self.row())[0],'reproduced');self.assertEqual(score(self.row(logFC=-2))[0],'contradicted');self.assertEqual(score(self.row(padj=.2))[0],'direction_only')
 def test_missing_not_failure(self):self.assertEqual(score(self.row(logFC=float('nan')))[0],'untestable')
 def test_nominal_is_explicit(self):
  self.assertEqual(score(self.row(paper='rodriguez2025',gene='RELN',cell_type='Inhibitory neuron',direction='down',logFC=-.9,padj=.07))[0],'reproduced')
 def test_invalid_contrast(self):self.assertEqual(score(self.row(analysis='archive_normalized_mean_default'))[0],'untestable')
if __name__=='__main__':unittest.main()
