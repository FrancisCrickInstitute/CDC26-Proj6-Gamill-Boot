"""Check separate paper programs and their embedded R models."""
import ast
import importlib
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contract import ROOT

PAPERS = ['nguyen2020', 'grubman2019', 'chia2025', 'rodriguez2025',
          'farrell2025', 'estrella2026']


class SeparateScripts(unittest.TestCase):
    def test_each_script_owns_its_analysis(self):
        for paper in PAPERS:
            with self.subTest(paper=paper):
                module = importlib.import_module('papers.' + paper)
                path = ROOT/'papers'/f'{paper}.py'
                tree = ast.parse(path.read_text())
                definitions = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
                self.assertTrue({'main', 'run_panel', 'finish'} <= definitions)
                if paper not in ['farrell2025', 'estrella2026']:
                    self.assertTrue({'extract', 'verdict'} <= definitions)
                self.assertEqual(module.CONFIG, json.loads(path.with_suffix('.json').read_text()))
                self.assertNotIn('from validate import', path.read_text())
                self.assertNotIn('engine.R', path.read_text())
                self.assertNotIn('models.R', path.read_text())
        self.assertFalse((ROOT/'validate.py').exists())

    def test_cli_help(self):
        for paper in PAPERS:
            result = subprocess.run([sys.executable, str(ROOT/'papers'/f'{paper}.py'), '--help'],
                                    capture_output=True, text=True, check=True)
            self.assertIn('--lock', result.stdout)
            self.assertIn('--out', result.stdout)
            self.assertNotIn('--paper', result.stdout)

    def test_unavailable_methods_emit_all_claims(self):
        import pandas as pd
        for paper, count in [('farrell2025', 5), ('estrella2026', 14)]:
            module = importlib.import_module('papers.' + paper)
            with tempfile.TemporaryDirectory() as directory:
                counts = module.run_panel({'mode':'paper','population':'study','source':{'sha256':'fixture'}}, Path(directory))
                self.assertEqual(counts, {'untestable': count})
                rows = pd.read_csv(Path(directory)/'verdicts.csv')
                self.assertEqual(len(rows), count)
                self.assertTrue(rows.reason.notna().all())

    def test_nguyen_missing_labels(self):
        from papers import nguyen2020
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            labels = root/'labels.csv'
            labels.write_text('cell_id,author_cell_type\nc1,Microglia\n')
            result = nguyen2020.run_panel({'mode':'paper','population':'study','source':{'sha256':'fixture'},'labels': {'path': str(labels)}}, root)
            self.assertEqual(result, {'untestable': 11})

    @unittest.skipUnless(shutil.which('Rscript'), 'R is unavailable')
    def test_embedded_r_syntax(self):
        for paper in ['grubman2019', 'chia2025', 'rodriguez2025']:
            module = importlib.import_module('papers.' + paper)
            with tempfile.TemporaryDirectory() as directory:
                model = Path(directory)/'model.R'
                model.write_text(module.R_MODEL)
                subprocess.run(['Rscript', '-e', 'parse(commandArgs(TRUE)[1])', str(model)],
                               check=True, capture_output=True)

    @unittest.skipUnless(shutil.which('Rscript'), 'R is unavailable')
    def test_embedded_models_with_planted_signal(self):
        check = subprocess.run(['Rscript', '-e',
            'quit(status=if(all(vapply(c("Matrix","edgeR","DESeq2"),requireNamespace,logical(1),quietly=TRUE)))0 else 1)'],
            capture_output=True)
        if check.returncode:
            self.skipTest('Numerical R tests need Matrix, edgeR and DESeq2')
        fixture = '''
set.seed(16)
m<-data.frame(donor_id=rep(paste0('d',1:12),each=25),diagnosis=rep(rep(c('Control','AD'),each=6),each=25),sex=rep(rep(c('F','M'),6),each=25))
x<-matrix(rnbinom(300*300,mu=10,size=5),300,300)
rownames(x)<-paste0('g',1:300)
x[1,m$diagnosis=='AD']<-x[1,m$diagnosis=='AD']+100
x<-Matrix(x,sparse=TRUE)
'''
        for paper in ['grubman2019', 'chia2025', 'rodriguez2025']:
            module = importlib.import_module('papers.' + paper)
            fit = ("cell_edger(x,m,'AD','Control')" if paper == 'grubman2019'
                   else "pb_fit(x,m,'AD','Control'" + (",'sex'" if paper == 'chia2025' else '') + ')')
            script = module.R_MODEL + fixture + '\nr<-' + fit + "\nstopifnot(r$logFC[r$gene=='g1']>2,r$padj[r$gene=='g1']<.001)\n"
            if paper == 'chia2025':
                script += "m$sex<-m$diagnosis;stopifnot(inherits(try(pb_fit(x,m,'AD','Control','sex'),silent=TRUE),'try-error'))\n"
            with tempfile.TemporaryDirectory() as directory:
                path = Path(directory)/'test.R'
                path.write_text(script)
                subprocess.run(['Rscript', str(path)], check=True, capture_output=True)
