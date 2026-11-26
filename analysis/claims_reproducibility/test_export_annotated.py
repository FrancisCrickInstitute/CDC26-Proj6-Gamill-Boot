import unittest,tempfile,argparse,json
from pathlib import Path
import anndata as ad,numpy as np,pandas as pd
from scipy import sparse,io
from export_annotated import export
class ExportTest(unittest.TestCase):
 def test_alternate_annotation_names(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t);x=ad.AnnData(sparse.csr_matrix([[2,3],[4,5]]),obs=pd.DataFrame({'person':['a','b'],'status':['healthy','case'],'label':['my_astro','my_astro']},index=['c1','c2']),var=pd.DataFrame({'symbol':['G','G']},index=['g1','g2']));x.layers['counts']=x.X.copy();x.write_h5ad(p/'test.h5ad')
   export(argparse.Namespace(input=p/'test.h5ad',out=p/'out',counts='layers/counts',sample_col='person',diagnosis_col='status',celltype_col='label',gene_col='symbol',diagnosis_map=None))
   self.assertEqual(json.load(open(p/'out/COMPLETE.json'))['count_sum'],14);m=pd.read_csv(p/'out/metadata.csv');self.assertEqual(m.author_cell_type.tolist(),['my_astro','my_astro']);self.assertEqual(json.load(open(p/'out/COMPLETE.json'))['n_genes'],1)
if __name__=='__main__':unittest.main()
