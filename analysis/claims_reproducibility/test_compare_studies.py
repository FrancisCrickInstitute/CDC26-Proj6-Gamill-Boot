import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
import pandas as pd
from compare_studies import main


class CompareTest(unittest.TestCase):
    def test_missing_gene_does_not_count_as_replication(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);(p/'input/de').mkdir(parents=True)
            (p/'input/COMPLETE.json').write_text('{}')
            for study,genes,lfc in [('GSE243292',['a','b'],[1,-1]),('GSE303823',['a'],[2])]:
                d=pd.DataFrame({'gene_id':genes,'gene':genes,'logFC':lfc,'SE':.1,'adj.P.Val':.001,'n_ref':4,'n_case':4,
                    'analysis_id':f'coarse|{study}|Prefrontal cortex|Astrocyte|AD_vs_Control'})
                d.to_csv(p/f'input/de/{study}__unadjusted.csv.gz',index=False)
            main(SimpleNamespace(input=p/'input',outdir=p/'out'))
            x=pd.read_csv(p/'out/gene_direction_support.csv.gz').set_index('gene_id')
            self.assertTrue(x.loc['a','all_tested_studies_significant_same_direction'])
            self.assertFalse(x.loc['b','all_tested_studies_same_direction'])
            self.assertFalse(x.loc['b','tested_in_every_available_study'])
            self.assertEqual(x.loc['b','n_studies_tested'],1)


if __name__=='__main__':unittest.main()
