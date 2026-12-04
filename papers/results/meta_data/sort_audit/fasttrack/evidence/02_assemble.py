"""Append finished per-study evidence tables to evidence.tsv.gz in the fixed study order, and write READY.

Append-only: each study is added as one new gzip member, so rows already in the file are never rewritten.
evidence_manifest.tsv records what the file holds; a study is refused if it is already there or out of order.

Input : <out-dir>/per_study/<GSE>_evidence.tsv.gz, <GSE>_panel_used.tsv, <GSE>_summary.json
Output: <out-dir>/evidence.tsv.gz, panel_used.tsv, evidence_manifest.tsv, READY
Usage : python 02_assemble.py --out-dir ... --studies GSE263468 GSE327289
"""
import argparse
import datetime
import gzip
import hashlib
import json
import os

ORDER = ["GSE263468", "GSE327289", "GSE243292", "GSE303823", "GSE284141", "GSE138852", "GSE287652"]
CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte",
           "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid",
           "endothelial", "mural", "fibroblast", "ependymal"]
COLS = (["cell_key", "library", "n_counts", "n_genes", "pct_mito", "doublet_score", "doublet_flag"]
        + [f"marker_frac__{c}" for c in CLASSES])


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_manifest(path):
    if not os.path.exists(path):
        return []
    with open(path) as fh:
        lines = fh.read().splitlines()
    return [dict(zip(lines[0].split("\t"), l.split("\t"))) for l in lines[1:] if l]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--studies", nargs="+", required=True)
    ap.add_argument("--order", nargs="+", default=ORDER, help="testing only")
    a = ap.parse_args()
    order = a.order
    per = os.path.join(a.out_dir, "per_study")
    ev_path = os.path.join(a.out_dir, "evidence.tsv.gz")
    man_path = os.path.join(a.out_dir, "evidence_manifest.tsv")
    pu_path = os.path.join(a.out_dir, "panel_used.tsv")
    man = read_manifest(man_path)
    have = [m["study"] for m in man]
    assert have == order[:len(have)], f"manifest out of order: {have}"
    want = order[len(have):len(have) + len(a.studies)]
    assert a.studies == want, f"next studies must be {want}, got {a.studies}"
    assert os.path.exists(ev_path) == bool(have), "evidence.tsv.gz and manifest disagree"
    for s in a.studies:
        f = os.path.join(per, f"{s}_evidence.tsv.gz")
        assert os.path.exists(f), f
        assert os.path.exists(os.path.join(per, f"{s}_summary.json")), s
    new_rows = []
    for s in a.studies:
        f = os.path.join(per, f"{s}_evidence.tsv.gz")
        first = not os.path.exists(ev_path)
        n = 0
        with gzip.open(f, "rt") as src:
            header = src.readline().rstrip("\n").split("\t")
            assert header == COLS, (s, header)
            with gzip.open(ev_path, "at", compresslevel=6) as dst:
                if first:
                    dst.write("\t".join(COLS) + "\n")
                for line in src:
                    assert line.startswith(s + ":"), (s, line[:40])
                    dst.write(line)
                    n += 1
        summ = json.load(open(os.path.join(per, f"{s}_summary.json")))
        assert n == summ["n_cells"], (s, n, summ["n_cells"])
        with open(os.path.join(per, f"{s}_panel_used.tsv")) as src:
            lines = src.read().splitlines()
        with open(pu_path, "a") as dst:
            if not os.path.exists(pu_path) or os.path.getsize(pu_path) == 0:
                dst.write(lines[0] + "\n")
            dst.write("\n".join(lines[1:]) + "\n")
        rec = {"study": s, "n_rows": str(n), "per_study_sha256": sha256(f),
               "appended_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
        new_rows.append(rec)
        with open(man_path, "a") as fh:
            if not man and s == a.studies[0]:
                fh.write("\t".join(rec.keys()) + "\n")
            fh.write("\t".join(rec.values()) + "\n")
        man.append(rec)
        print(f"appended {s}: {n} rows", flush=True)

    done = [m["study"] for m in man]
    todo = [s for s in order if s not in done]
    total = sum(int(m["n_rows"]) for m in man)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [f"F7 evidence READY, updated {now}",
             "",
             f"evidence.tsv.gz holds {total} nuclei from {len(done)} studies, in this order:"]
    lines += [f"  {m['study']}\t{m['n_rows']} rows\tappended {m['appended_utc']}" for m in man]
    lines += ["", "Still to come: " + (", ".join(todo) if todo else "none, all seven studies are in.")]
    if todo:
        lines += ["Rows for those studies will be appended to evidence.tsv.gz (append-only; rows above are not rewritten).",
                  "Read the file only while this READY says the studies you need are in it."]
    lines += ["", f"evidence.tsv.gz sha256 {sha256(ev_path)}",
              "Columns and caveats: README.md. Panel genes kept or pruned per study: panel_used.tsv.",
              "Read with keep_default_na=False: empty means not measured or not scored."]
    with open(os.path.join(a.out_dir, "READY"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
