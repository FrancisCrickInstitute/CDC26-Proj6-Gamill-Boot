"""Accept a complete six-paper run only when all receipts and outputs verify."""
import argparse
import csv
import json
from pathlib import Path
from contract import ROOT, sha, validate_lock


def verify(lock_path, run_root):
    lock = json.loads(lock_path.read_text())
    validate_lock(lock)
    with (ROOT/'claims.csv').open() as handle:
        expected = list(csv.DictReader(handle))
    all_rows = []
    papers = {lock['paper']} if lock['mode']=='paper' else {row['paper'] for row in expected}
    for paper in sorted(papers):
        output = run_root/paper
        receipt = json.loads((output/'COMPLETE.json').read_text())
        if (output/'FAILED.txt').exists():
            raise ValueError(f'{paper}: failure marker present')
        if receipt['paper'] != paper or receipt['lock_sha256'] != sha(lock_path):
            raise ValueError(f'{paper}: receipt identity or lock mismatch')
        if receipt.get('input_mode') != lock['mode'] or receipt.get('population') != lock['population']:
            raise ValueError(f'{paper}: input mode or population mismatch')
        if receipt['source'] != lock['source']:
            raise ValueError(f'{paper}: source mismatch')
        if json.loads((output/'frozen_lock.json').read_text()) != lock:
            raise ValueError(f'{paper}: archived lock mismatch')
        listed = receipt['outputs']
        actual = {str(p.relative_to(output)) for p in output.rglob('*')
                  if p.is_file() and p.name != 'COMPLETE.json'}
        if set(listed) != actual or not {'verdicts.csv', 'frozen_lock.json'} <= actual:
            raise ValueError(f'{paper}: output inventory mismatch')
        for name, digest in listed.items():
            path = (output/name).resolve()
            if not path.is_relative_to(output.resolve()) or sha(path) != digest:
                raise ValueError(f'{paper}: output hash mismatch: {name}')
        with (output/'verdicts.csv').open() as handle:
            rows = list(csv.DictReader(handle))
        ids = [row['claim_id'] for row in rows]
        expected_ids = {row['claim_id'] for row in expected if row['paper'] == paper}
        if len(ids) != len(set(ids)) or set(ids) != expected_ids:
            raise ValueError(f'{paper}: claim coverage mismatch')
        counts = {}
        for row in rows:
            counts[row['verdict']] = counts.get(row['verdict'], 0) + 1
        if counts != receipt['verdict_counts']:
            raise ValueError(f'{paper}: verdict count mismatch')
        all_rows.extend(rows)
    return len(all_rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--lock', type=Path, required=True)
    parser.add_argument('--run-root', type=Path, required=True)
    args = parser.parse_args()
    print(f'Verified {verify(args.lock, args.run_root)} claims for this input lock.')
