import unittest
import numpy as np,pandas as pd
from prepare import select
class SamplingTests(unittest.TestCase):
    def test_strata_and_order_invariance(self):
        m=pd.DataFrame({'study':['a']*12,'donor_id':['d1']*6+['d2']*6,'brain_region':['r']*12,'cell_type':['micro']*12,'diagnosis':['AD']*6+['Control']*6,'qc_recommended_keep':[True]*11+[False]},index=[f'c{i}' for i in range(12)])
        a=select(m,3);b=select(m.sample(frac=1,random_state=4),3)
        self.assertEqual(a.index.tolist(),b.index.tolist());self.assertEqual(a.groupby('donor_id').size().tolist(),[3,3]);self.assertNotIn('c11',a.index)
        self.assertEqual(len(select(m,100)),11)
        self.assertEqual(set(select(m).index),set(m.index[:-1]))
    def test_exclusion(self):
        m=pd.DataFrame({'study':['GSE263468'],'donor_id':['d'],'brain_region':['r'],'cell_type':['c'],'diagnosis':['AD'],'qc_recommended_keep':[True]})
        with self.assertRaises(ValueError):select(m)

class AggregationTests(unittest.TestCase):
    def test_selected_counts_and_duplicate_symbols(self):
        import tempfile,json,h5py
        from pathlib import Path
        from scipy import sparse,io
        from prepare import run
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp);src=p/'input.h5ad'
            with h5py.File(src,'w') as h:
                def frame(name,index,cols):
                    g=h.create_group(name);g.attrs['_index']='_index';g.attrs['column-order']=list(cols)
                    g.create_dataset('_index',data=index,dtype=h5py.string_dtype())
                    for key,val in cols.items():
                        if isinstance(val[0],str):g.create_dataset(key,data=val,dtype=h5py.string_dtype())
                        else:g.create_dataset(key,data=val)
                cols={'study':['test']*4,'donor_id':['d1','d1','d2','d2'],'brain_region':['r']*4,'cell_type':['c']*4,'diagnosis':['AD','AD','Control','Control'],'qc_recommended_keep':[True,False,True,True],'ad_subtype':['NA']*4,'ad_stage':['NA']*4,'age':[60]*4,'sex':['M']*4,'donor_pooled':['False']*4,'amyloid_status':['NA']*4,'tau_status':['NA']*4}
                frame('obs',['a','b','c','d'],cols);frame('var',['v1','v2','v3'],{'gene_symbol':['G','G','H']})
                x=sparse.csr_matrix([[1,2,3],[999,999,999],[4,5,6],[7,8,9]])
                g=h.create_group('layers/counts');g.attrs['encoding-type']='csr_matrix';g.attrs['shape']=x.shape
                for key,val in [('data',x.data),('indices',x.indices),('indptr',x.indptr)]:g.create_dataset(key,data=val)
            run(str(src),str(p/'out'))
            counts=io.mmread(p/'out/counts.mtx.gz').toarray()
            np.testing.assert_array_equal(counts,[[3,24],[3,15]])
            receipt=json.loads((p/'out/COMPLETE.json').read_text());self.assertEqual(receipt['count_sum'],45);self.assertEqual(receipt['selected_cells'],3)

if __name__=='__main__':unittest.main()
