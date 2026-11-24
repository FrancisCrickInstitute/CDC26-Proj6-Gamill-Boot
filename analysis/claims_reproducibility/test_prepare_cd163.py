import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
import anndata as ad
import numpy as np
import pandas as pd
from scipy import sparse
from prepare_cd163 import run


class PrepareTest(unittest.TestCase):
    def test_exact_retained_microglia_and_count_source(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)
            original=ad.AnnData(sparse.csr_matrix([[1,2],[3,4],[5,6]]),
                obs=pd.DataFrame({'sampleID':['1','1','2'],
                    'microglia_subpopulations':['ARM','Homeostatic','ARM']},index=['a','b','c']),
                var=pd.DataFrame(index=['CD163','GENE2']))
            original.write_h5ad(p/'source.h5ad')
            final=ad.AnnData(sparse.csr_matrix([[.1,.2],[.3,.4]]),
                obs=pd.DataFrame({'coarse_label':['Microglia/Immune','Astrocyte']},
                    index=['GSE243292_a','GSE243292_b']),
                var=pd.DataFrame({'gene_symbol':['CD163','GENE2']},index=['g1','g2']))
            final.layers['counts']=sparse.csr_matrix([[10,20],[30,40]])
            final.write_h5ad(p/'final.h5ad')
            run(SimpleNamespace(source=p/'source.h5ad',fable=p/'final.h5ad',outdir=p/'out'))
            result=ad.read_h5ad(p/'out/fable_retained.h5ad')
            self.assertEqual(result.obs_names.tolist(),['a'])
            np.testing.assert_array_equal(result.X.toarray(),[[10,20]])
            self.assertEqual(result.obs.microglia_subpopulations.iloc[0],'ARM')


if __name__=='__main__':unittest.main()
