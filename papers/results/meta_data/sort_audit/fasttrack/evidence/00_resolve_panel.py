"""Resolve the symbols of panel_spec.tsv to Ensembl gene IDs and write marker_panels.tsv.

Runs on the Mac, before any data is read: it touches only the panel specification and the
Ensembl REST service (GRCh38, the release reported by /info/data is written into the output).

Input : panel_spec.tsv (broad_class, symbol, source, separates, note)
Output: marker_panels.tsv (broad_class, gene_id, symbol, source, separates, note, ensembl_release)
Usage : python 00_resolve_panel.py --spec panel_spec.tsv --out marker_panels.tsv
"""
import argparse
import csv
import json
import sys
import urllib.request

CLASSES = ["excitatory_neuron", "inhibitory_neuron", "astrocyte", "oligodendrocyte",
           "oligodendrocyte_precursor", "microglia", "other_myeloid", "lymphoid",
           "endothelial", "mural", "fibroblast", "ependymal"]
SERVER = "https://rest.ensembl.org"


def get(path):
    req = urllib.request.Request(SERVER + path, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def post(path, payload):
    req = urllib.request.Request(SERVER + path, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with open(a.spec) as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    classes = [r["broad_class"] for r in rows]
    assert set(classes) == set(CLASSES), set(classes) ^ set(CLASSES)
    syms = [r["symbol"] for r in rows]
    dup = {s for s in syms if syms.count(s) > 1}
    assert not dup, f"a gene may sit in one panel only: {dup}"
    for c in CLASSES:
        n = classes.count(c)
        assert 4 <= n <= 10, (c, n)
    release = get("/info/data")["releases"]
    hits = post("/lookup/symbol/homo_sapiens", {"symbols": syms})
    out = []
    for r in rows:
        h = hits.get(r["symbol"])
        if h is None:
            sys.exit(f"no Ensembl gene for symbol {r['symbol']}")
        assert h.get("display_name") == r["symbol"], (r["symbol"], h.get("display_name"))
        assert h["id"].startswith("ENSG"), h["id"]
        assert h.get("seq_region_name") in [str(i) for i in range(1, 23)] + ["X", "Y", "MT"], (r["symbol"], h.get("seq_region_name"))
        out.append({**r, "gene_id": h["id"], "ensembl_release": str(release[0])})
    cols = ["broad_class", "gene_id", "symbol", "source", "separates", "note", "ensembl_release"]
    with open(a.out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        for c in CLASSES:
            for r in out:
                if r["broad_class"] == c:
                    w.writerow({k: r[k] for k in cols})
    print(f"wrote {len(out)} genes in {len(CLASSES)} panels, Ensembl release {release[0]}")


if __name__ == "__main__":
    main()
