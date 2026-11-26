"""estrella2026: documented primary-method limitation.

This file owns this paper's analysis and scoring; no central analysis dispatcher.
Only input integrity and H5AD decoding use shared infrastructure.
The six-study biological validation remains pending.
"""
import argparse
import datetime
import json
import os
import sys
import traceback
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contract import ROOT, sha, validate_lock
PAPER = 'estrella2026'
CONFIG = {'paper': 'estrella2026',
 'study': 'GSE327289',
 'primary_method': None,
 'primary_unavailable_reason': 'Published MAST fixed-donor design confounds donor and '
                               'diagnosis; no unique disease estimate.',
 'interpretation': 'Paper-method reconstruction on the frozen input; input mode and '
                   'population are recorded separately.',
 'claim_count': 14,
 'seed': 20261113}

def finish(claims, rows, out, lock):
    import pandas as pd
    result = pd.DataFrame(rows)
    if set(result.claim_id) != set(claims.claim_id) or result.claim_id.duplicated().any():
        raise ValueError('Incomplete or duplicated verdict set')
    result['input_mode'] = lock['mode']
    result['population'] = lock['population']
    result['source_sha256'] = lock['source']['sha256']
    result.to_csv(out / 'verdicts.csv', index=False)
    return result.verdict.value_counts().to_dict()

def run_panel(lock, out):
    import pandas as pd
    cfg = CONFIG
    claims = pd.read_csv(ROOT / 'claims.csv').fillna({'brain_region': ''})
    claims = claims[claims.paper.eq('estrella2026')]
    if len(claims) != cfg['claim_count']:
        raise ValueError('Unexpected claim count')
    rows = []
    for _, c in claims.iterrows():
        rows.append({**c.to_dict(), 'verdict': 'untestable', 'reason': cfg['primary_unavailable_reason'], 'method': 'not identifiable or subtype unavailable'})
    return finish(claims, rows, out, lock)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--lock', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    a = p.parse_args()
    for name in ['OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS']:
        os.environ[name] = '1'
    lock_hash = sha(a.lock)
    lock = json.loads(a.lock.read_text())
    validate_lock(lock)
    if lock['mode']=='paper' and lock['paper']!=PAPER:
        raise ValueError('Paper input lock belongs to another paper')
    a.out.mkdir(parents=True, exist_ok=False)
    (a.out / 'frozen_lock.json').write_text(json.dumps(lock, indent=2))
    try:
        counts = run_panel(lock, a.out)
        if sha(a.lock) != lock_hash:
            raise ValueError('Lock changed during execution')
        validate_lock(lock)
        receipt = {'paper': PAPER, 'input_mode': lock['mode'], 'population': lock['population'], 'source': lock['source'], 'lock_sha256': sha(a.lock), 'completed_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'verdict_counts': counts, 'outputs': {str(f.relative_to(a.out)): sha(f) for f in sorted(a.out.rglob('*')) if f.is_file()}}
        (a.out / 'COMPLETE.json').write_text(json.dumps(receipt, indent=2))
    except Exception:
        (a.out / 'FAILED.txt').write_text(traceback.format_exc())
        raise
if __name__ == '__main__':
    main()
