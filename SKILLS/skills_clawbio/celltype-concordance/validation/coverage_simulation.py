#!/usr/bin/env python3
"""Coverage simulation for the confidence intervals of celltype-concordance.

No published study covers this case: a handful of donors, hundreds to thousands
of cells each, proportions near 1. This script simulates it and reports the
coverage and width of every interval the skill computes, so the choice of the
primary interval rests on evidence and not on analogy.

Part A, per-class Jaccard as a clustered proportion. For each donor the size
of the union m_d is drawn (unequal sizes, some donors with no cell of the
class) and the intersection y_d from one of two heterogeneity models:

  beta      y_d ~ BetaBinomial(m_d, J, icc): donors vary smoothly around J
  minority  20% of donors carry all the disagreement, the rest agree perfectly

Part B, summary measures on a seven-class table with brain-like prevalences,
donor-level composition and agreement varying between donors.

Intervals compared for a class: wilson (the skill's primary: variance corrected
for unequal donor sizes, Satterthwaite degrees of freedom, zero variance set to
the number of donors), wilson_zero_cells (the same with zero variance set to
the cell count), clopper_pearson on the same effective sample size, donor_unit
(each donor one observation), wilson_uncorrected (K/(K-1) variance and K-1
degrees of freedom, the form in the survey literature), wilson_design (that
without the degrees-of-freedom adjustment), wilson_kish (model-based design
effect), wald_t, jackknife, bootstrap (donor percentile) and naive (cells).

    python skills/celltype-concordance/validation/coverage_simulation.py \
        --output out/ --grid full --workers 8

Coverage is judged against Bradley's liberal criterion for a nominal 95%
interval, 0.925 to 0.975 (Bradley 1978, Br J Math Stat Psychol 31:144).
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import itertools
import json
import math
import multiprocessing as mp
import sys
import time
from pathlib import Path

import numpy as np

_SKILL_DIR = Path(__file__).resolve().parents[1]
BRADLEY = (0.925, 0.975)
METHODS_A = ("wilson", "wilson_zero_cells", "clopper_pearson", "donor_unit", "wilson_uncorrected",
             "wilson_design", "wilson_kish", "wald_t", "jackknife", "bootstrap", "naive")
GRIDS = {
    "full": {"donors": (8, 15, 20, 46), "jaccard": (0.6, 0.75, 0.9, 0.95, 0.99), "icc": (0.005, 0.02, 0.1, 0.3),
             "size": ("small", "medium", "large"), "reps_a": 2000, "accuracy": (0.8, 0.9, 0.97),
             "icc_b": (0.01, 0.1), "reps_b": 500, "chunk_b": 100, "n_boot_b": 200, "cells_b": 500},
    "reduced": {"donors": (8, 15, 20, 46), "jaccard": (0.6, 0.75, 0.9, 0.95, 0.99), "icc": (0.005, 0.02, 0.1, 0.3),
                "size": ("small", "medium", "large"), "reps_a": 1000, "accuracy": (0.9, 0.97),
                "icc_b": (0.01, 0.1), "reps_b": 150, "chunk_b": 50, "n_boot_b": 100, "cells_b": 300},
    "tiny": {"donors": (8, 20), "jaccard": (0.9, 0.99), "icc": (0.02, 0.3), "size": ("medium",), "reps_a": 60,
             "accuracy": (0.9,), "icc_b": (0.1,), "reps_b": 8, "chunk_b": 5, "n_boot_b": 30, "cells_b": 150},
}
SIZE_MEDIAN = {"small": 30, "medium": 300, "large": 3000}
PREVALENCE = np.array([0.36, 0.30, 0.12, 0.10, 0.06, 0.04, 0.02])


def _stats():
    name = "celltype_concordance_stats"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, _SKILL_DIR / f"{name}.py")
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
    return sys.modules[name]


def _beta_params(mean: float, icc: float) -> tuple[float, float]:
    return mean * (1 - icc) / icc, (1 - mean) * (1 - icc) / icc


def draw_class(rng, donors: int, jaccard: float, icc: float, size: str, model: str) -> tuple[np.ndarray, np.ndarray]:
    """Per-donor (intersection, union) for one class."""
    m = rng.poisson(SIZE_MEDIAN[size] * rng.lognormal(0.0, 0.8, size=donors))
    if model == "beta":
        a, b = _beta_params(jaccard, icc)
        p = rng.beta(a, b, size=donors)
    else:
        bad = rng.random(donors) < 0.2
        p = np.where(bad, 1 - (1 - jaccard) / 0.2, 1.0)
    return rng.binomial(m, p), m


def run_cell_a(task: dict) -> dict:
    st = _stats()
    rng = np.random.default_rng(task["seed"])
    truth = task["jaccard"]
    hit = dict.fromkeys(METHODS_A, 0)
    low = dict.fromkeys(METHODS_A, 0)
    width = dict.fromkeys(METHODS_A, 0.0)
    n = dict.fromkeys(METHODS_A, 0)
    zero = unusable = 0
    for _ in range(task["reps"]):
        y, m = draw_class(rng, task["donors"], truth, task["icc"], task["size"], task["model"])
        r = st.clustered_proportion(y, m, zero_variance="donors")
        if math.isnan(r["wilson_lo"]):
            unusable += 1
            continue
        zero += r["zero_variance"]
        bounds = {k: (r[f"{k}_lo"], r[f"{k}_hi"]) for k in METHODS_A if f"{k}_lo" in r}
        if r["zero_variance"]:
            bounds["wilson_zero_cells"] = st.wilson(r["estimate"], r["n_cells"])
        else:
            bounds["wilson_zero_cells"] = bounds["wilson"]
        bounds["bootstrap"] = st.bootstrap_proportion(y, m, task["n_boot"], rng)
        for k, (lo, hi) in bounds.items():
            n[k] += 1
            if math.isnan(lo):  # the method gave no interval where the primary one did: a miss
                continue
            hit[k] += lo <= truth <= hi
            low[k] += hi < truth
            width[k] += hi - lo
    out = {k: task[k] for k in ("model", "donors", "jaccard", "icc", "size")}
    out.update(reps=task["reps"], zero_variance_rate=zero / max(task["reps"] - unusable, 1),
               not_estimable_rate=unusable / task["reps"])
    for k in METHODS_A:
        out[f"{k}_coverage"] = hit[k] / n[k] if n[k] else float("nan")
        out[f"{k}_width"] = width[k] / n[k] if n[k] else float("nan")
        out[f"{k}_below_truth"] = low[k] / n[k] if n[k] else float("nan")
    return out


def population_table(accuracy: float) -> np.ndarray:
    """Expected author x ours proportions: rarer classes agree a little less, errors go mostly next door."""
    c = len(PREVALENCE)
    acc = np.clip(accuracy - 0.05 * (np.arange(c) / (c - 1)), 0.5, 1.0)
    table = np.zeros((c, c))
    for k in range(c):
        table[k, k] = PREVALENCE[k] * acc[k]
        others = np.full(c, 0.3 / (c - 2))
        others[k], others[(k + 1) % c] = 0.0, 0.7
        table[k] += PREVALENCE[k] * (1 - acc[k]) * others
    return table


def draw_table(rng, donors: int, accuracy: float, icc: float, cells: int) -> np.ndarray:
    c = len(PREVALENCE)
    acc = np.clip(accuracy - 0.05 * (np.arange(c) / (c - 1)), 0.5, 1.0)
    out = np.zeros((donors, c, c))
    for d in range(donors):
        n = rng.poisson(cells * rng.lognormal(0.0, 0.6))
        comp = rng.multinomial(n, rng.dirichlet(PREVALENCE * 50))
        for k in range(c):
            a, b = _beta_params(acc[k], icc)
            agree = rng.binomial(comp[k], rng.beta(a, b))
            out[d, k, k] += agree
            others = np.full(c, 0.3 / (c - 2))
            others[k], others[(k + 1) % c] = 0.0, 0.7
            out[d, k] += rng.multinomial(comp[k] - agree, others)
    return out


def run_cell_b(task: dict) -> dict:
    """One chunk of replicates for one summary scenario: raw tallies, added up by collect_b."""
    st = _stats()
    rng = np.random.default_rng(task["seed"])
    pop = population_table(task["accuracy"])
    truth = st.LevelCounts.from_partition(pop[None] * 1e7).summary((pop * 1e7).ravel())
    tally: dict = {}
    for _ in range(task["reps"]):
        counts = st.LevelCounts.from_partition(draw_table(rng, task["donors"], task["accuracy"], task["icc"],
                                                          task["cells"]))
        for row in st.summarise_level(counts, n_boot=task["n_boot"], seed=int(rng.integers(1 << 31)),
                                      n_naive=task["n_boot"]):
            for kind in ("primary", "bootstrap", "naive"):
                lo, hi = row[f"{kind}_lo"], row[f"{kind}_hi"]
                if math.isnan(lo):
                    continue
                t = tally.setdefault((row["metric"], kind, row["primary_method"]), [0, 0, 0.0, 0])
                t[0] += 1
                t[1] += lo <= truth[row["metric"]] <= hi
                t[2] += hi - lo
                t[3] += hi < truth[row["metric"]]
    return {"key": (task["donors"], task["accuracy"], task["icc"]), "truth": truth, "tally": tally}


def collect_b(chunks: list[dict]) -> list[dict]:
    total: dict = {}
    truth: dict = {}
    for c in chunks:
        truth[c["key"]] = c["truth"]
        for k, v in c["tally"].items():
            t = total.setdefault((c["key"], k), [0, 0, 0.0, 0])
            for i in range(4):
                t[i] += v[i]
    rows = [{"donors": key[0], "accuracy": key[1], "icc": key[2], "metric": metric,
             "interval": kind if kind != "primary" else method, "truth": truth[key][metric], "reps": n,
             "coverage": hits / n, "width": width / n, "below_truth": below / n}
            for (key, (metric, kind, method)), (n, hits, width, below) in total.items()]
    return sorted(rows, key=lambda r: (r["donors"], r["accuracy"], r["icc"], r["metric"], r["interval"]))


def _write(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (format(v, ".6g") if isinstance(v, float) else v) for k, v in r.items()})


def _band(values: list[float]) -> str:
    vals = [v for v in values if not math.isnan(v)]
    inside = sum(BRADLEY[0] <= v <= BRADLEY[1] for v in vals)
    under = sum(v < BRADLEY[0] for v in vals)
    return f"{inside}/{len(vals)} | {under} | {len(vals) - inside - under} | {min(vals):.3f} | {np.median(vals):.3f}"


def report(rows_a: list[dict], rows_b: list[dict], cfg: dict) -> str:
    lines = [f"# Coverage simulation ({cfg['grid']} grid)", "",
             f"Seed {cfg['seed']}; {cfg['reps_a']} replicates per per-class scenario, {cfg['reps_b']} per "
             f"summary scenario; nominal level 95%. With {cfg['reps_a']} replicates the Monte Carlo standard "
             f"error of a coverage near 0.95 is {math.sqrt(0.95 * 0.05 / cfg['reps_a']):.4f}.", "",
             "Bradley's liberal range for a 95% interval is 0.925 to 0.975. *Inside* counts scenarios in the "
             "range, *under* those below it (the interval misses too often), *over* those above it (wider than "
             "needed).", "", "## Per-class Jaccard", ""]
    for model in ("beta", "minority"):
        sub = [r for r in rows_a if r["model"] == model]
        if not sub:
            continue
        lines += [f"### Heterogeneity model: {model} ({len(sub)} scenarios)", "",
                  "| Interval | Inside | Under | Over | Lowest coverage | Median coverage | Median width |",
                  "|---|---|---|---|---|---|---|"]
        for k in METHODS_A:
            widths = [r[f"{k}_width"] for r in sub if not math.isnan(r[f"{k}_width"])]
            lines.append(f"| {k} | {_band([r[f'{k}_coverage'] for r in sub])} | {np.median(widths):.4f} |")
        lines.append("")
    typical = [r for r in rows_a if r["model"] == "beta" and r["donors"] >= 15 and r["icc"] <= 0.1
               and r["size"] != "small"]
    if typical:
        lines += [f"### Regimes that match a typical study ({len(typical)} scenarios)", "",
                  "Beta model, 15 or more donors, ICC of 0.1 or less, medium or large donors.", "",
                  "| Interval | Inside | Under | Over | Lowest coverage | Median coverage | Median width |",
                  "|---|---|---|---|---|---|---|"]
        for k in METHODS_A:
            widths = [r[f"{k}_width"] for r in typical if not math.isnan(r[f"{k}_width"])]
            lines.append(f"| {k} | {_band([r[f'{k}_coverage'] for r in typical])} | {np.median(widths):.4f} |")
        lines.append("")
    low = [r for r in rows_a if r["wilson_coverage"] < BRADLEY[0]]
    lines += ["### Where the primary interval (wilson) falls below the range", ""]
    if low:
        lines += ["| Model | ICC | Jaccard | Scenarios | Lowest coverage | donor_unit coverage there |",
                  "|---|---|---|---|---|---|"]
        for model, icc, j in sorted({(r["model"], r["icc"], r["jaccard"]) for r in low}):
            sub = [r for r in low if (r["model"], r["icc"], r["jaccard"]) == (model, icc, j)]
            lines.append(f"| {model} | {icc} | {j} | {len(sub)} | {min(r['wilson_coverage'] for r in sub):.3f} | "
                         f"{min(r['donor_unit_coverage'] for r in sub):.3f} |")
    else:
        lines.append("Nowhere.")
    lines.append("")
    lines += ["### Coverage by number of donors and true Jaccard (beta model, all ICC and sizes pooled)", "",
              "| Donors | Jaccard | " + " | ".join(METHODS_A) + " | zero-variance rate |",
              "|---|---|" + "---|" * (len(METHODS_A) + 1)]
    beta = [r for r in rows_a if r["model"] == "beta"]
    for k_d, j in sorted({(r["donors"], r["jaccard"]) for r in beta}):
        sub = [r for r in beta if r["donors"] == k_d and r["jaccard"] == j]
        cells = " | ".join(f"{np.nanmean([r[f'{m}_coverage'] for r in sub]):.3f}" for m in METHODS_A)
        lines.append(f"| {k_d} | {j} | {cells} | {np.mean([r['zero_variance_rate'] for r in sub]):.3f} |")
    lines += ["", "### Coverage by ICC and donor size (beta model, donors and Jaccard pooled)", "",
              "| ICC | Size | " + " | ".join(METHODS_A) + " |", "|---|---|" + "---|" * len(METHODS_A)]
    for icc, size in sorted({(r["icc"], r["size"]) for r in beta}):
        sub = [r for r in beta if r["icc"] == icc and r["size"] == size]
        lines.append(f"| {icc} | {size} | " + " | ".join(
            f"{np.nanmean([r[f'{m}_coverage'] for r in sub]):.3f}" for m in METHODS_A) + " |")
    minority = [r for r in rows_a if r["model"] == "minority"]
    if minority:
        lines += ["", "### Minority model: coverage by donors and Jaccard (sizes pooled)", "",
                  "| Donors | Jaccard | " + " | ".join(METHODS_A) + " | zero-variance rate |",
                  "|---|---|" + "---|" * (len(METHODS_A) + 1)]
        for k_d, j in sorted({(r["donors"], r["jaccard"]) for r in minority}):
            sub = [r for r in minority if r["donors"] == k_d and r["jaccard"] == j]
            cells = " | ".join(f"{np.nanmean([r[f'{m}_coverage'] for r in sub]):.3f}" for m in METHODS_A)
            lines.append(f"| {k_d} | {j} | {cells} | {np.mean([r['zero_variance_rate'] for r in sub]):.3f} |")
    lines += ["", "## Summary measures", "",
              "| Measure | Interval | Inside | Under | Over | Lowest coverage | Median coverage | Median width |",
              "|---|---|---|---|---|---|---|---|"]
    for metric, interval in sorted({(r["metric"], r["interval"]) for r in rows_b}):
        sub = [r for r in rows_b if r["metric"] == metric and r["interval"] == interval]
        lines.append(f"| {metric} | {interval} | {_band([r['coverage'] for r in sub])} | "
                     f"{np.median([r['width'] for r in sub]):.4f} |")
    lines += ["", "### Summary measures by number of donors (accuracy and ICC pooled)", "",
              "| Measure | Interval | " + " | ".join(str(d) for d in sorted({r['donors'] for r in rows_b})) + " |",
              "|---|---|" + "---|" * len({r["donors"] for r in rows_b})]
    for metric, interval in sorted({(r["metric"], r["interval"]) for r in rows_b}):
        cells = []
        for d in sorted({r["donors"] for r in rows_b}):
            sub = [r["coverage"] for r in rows_b if (r["metric"], r["interval"], r["donors"]) == (metric, interval, d)]
            cells.append(f"{np.mean(sub):.3f}")
        lines.append(f"| {metric} | {interval} | " + " | ".join(cells) + " |")
    lines.append("")
    return "\n".join(lines)


def _read(path: Path) -> list[dict]:
    def cast(v: str):
        try:
            return int(v)
        except ValueError:
            try:
                return float(v)
            except ValueError:
                return v
    with path.open(newline="", encoding="utf-8") as fh:
        return [{k: cast(v) for k, v in row.items()} for row in csv.DictReader(fh, delimiter="\t")]


def merge(parts: list[Path], output: Path) -> int:
    """Combine runs that each covered part of one grid (same grid and seed) into one report."""
    cfgs = [json.loads((d / "coverage_config.json").read_text(encoding="utf-8")) for d in parts]
    if len({(c["grid"], c["seed"], c["n_boot_a"]) for c in cfgs}) != 1:
        raise SystemExit("ERROR: the runs to merge differ in grid, seed or bootstrap size")
    rows_a = [r for d in parts if (d / "coverage_per_class.tsv").exists() for r in _read(d / "coverage_per_class.tsv")]
    rows_b = [r for d in parts if (d / "coverage_summary_metrics.tsv").exists()
              for r in _read(d / "coverage_summary_metrics.tsv")]
    keys_a = [(r["model"], r["donors"], r["jaccard"], r["icc"], r["size"]) for r in rows_a]
    keys_b = [(r["donors"], r["accuracy"], r["icc"], r["metric"], r["interval"]) for r in rows_b]
    if len(set(keys_a)) != len(keys_a) or len(set(keys_b)) != len(keys_b):
        raise SystemExit("ERROR: the runs to merge overlap")
    cfg = dict(cfgs[0], merged_from=[str(d) for d in parts], scenarios_a=len(rows_a),
               scenarios_b=len({k[:3] for k in keys_b}), seconds=round(sum(c["seconds"] for c in cfgs), 1),
               part="merged", donors=sorted({r["donors"] for r in rows_a + rows_b}))
    expected = cfgs[0]["scenarios_a_full"], cfgs[0]["scenarios_b_full"]
    if (cfg["scenarios_a"], cfg["scenarios_b"]) != expected:
        raise SystemExit(f"ERROR: merged runs cover {cfg['scenarios_a']} per-class and {cfg['scenarios_b']} summary "
                         f"scenarios; the full grid has {expected[0]} and {expected[1]}")
    output.mkdir(parents=True, exist_ok=True)
    _write(output / "coverage_per_class.tsv", rows_a)
    _write(output / "coverage_summary_metrics.tsv", rows_b)
    (output / "coverage_config.json").write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    (output / "coverage_report.md").write_text(report(rows_a, rows_b, cfg), encoding="utf-8")
    print(f"merged {len(parts)} runs: {output / 'coverage_report.md'}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Coverage of the celltype-concordance intervals by simulation.")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--grid", choices=sorted(GRIDS), default="full")
    p.add_argument("--workers", type=int, default=1, help="Processes; pass it explicitly inside a container")
    p.add_argument("--seed", type=int, default=20261112)
    p.add_argument("--n-boot", type=int, default=500, help="Donor bootstrap resamples per per-class replicate")
    p.add_argument("--part", choices=["all", "A", "B"], default="all",
                   help="A: per-class Jaccard; B: summary measures. For splitting a grid over several jobs")
    p.add_argument("--donors", default="", help="Only these donor counts, comma-separated (default: all)")
    p.add_argument("--accuracy", default="", help="Part B only: only these accuracies, comma-separated")
    p.add_argument("--merge", type=Path, nargs="+", help="Output directories of partial runs to combine")
    args = p.parse_args(argv)
    if args.merge:
        return merge(args.merge, args.output)
    grid = GRIDS[args.grid]
    only = {int(x) for x in args.donors.split(",") if x.strip()}
    only_acc = {float(x) for x in args.accuracy.split(",") if x.strip()}
    args.output.mkdir(parents=True, exist_ok=True)
    seeds = iter(np.random.SeedSequence(args.seed).generate_state(100_000).tolist())
    tasks_a = [{"model": "beta", "donors": d, "jaccard": j, "icc": i, "size": s, "reps": grid["reps_a"],
                "n_boot": args.n_boot, "seed": next(seeds)}
               for d, j, i, s in itertools.product(grid["donors"], grid["jaccard"], grid["icc"], grid["size"])]
    tasks_a += [{"model": "minority", "donors": d, "jaccard": j, "icc": 0.0, "size": s, "reps": grid["reps_a"],
                 "n_boot": args.n_boot, "seed": next(seeds)}
                for d, j, s in itertools.product(grid["donors"], [x for x in grid["jaccard"] if x >= 0.9],
                                                 grid["size"])]
    # Summary scenarios are cut into chunks of replicates so that no single task is long.
    chunk = grid["chunk_b"]
    tasks_b = [{"donors": d, "accuracy": a, "icc": i, "reps": min(chunk, grid["reps_b"] - c * chunk),
                "n_boot": grid["n_boot_b"], "cells": grid["cells_b"], "seed": next(seeds)}
               for d, a, i in itertools.product(grid["donors"], grid["accuracy"], grid["icc_b"])
               for c in range(math.ceil(grid["reps_b"] / chunk))]
    # Seeds were drawn for the whole grid above, so a split run gives the numbers an unsplit one would.
    full = len(tasks_a), len({(t["donors"], t["accuracy"], t["icc"]) for t in tasks_b})
    tasks_a = [t for t in tasks_a if args.part in ("all", "A") and (not only or t["donors"] in only)]
    tasks_b = [t for t in tasks_b if args.part in ("all", "B") and (not only or t["donors"] in only)
               and (not only_acc or t["accuracy"] in only_acc)]
    tasks_b.sort(key=lambda t: -t["donors"])  # longest first, so the pool balances
    start = time.time()
    if args.workers > 1:
        ctx = mp.get_context("fork" if "fork" in mp.get_all_start_methods() else "spawn")
        with ctx.Pool(args.workers) as pool:
            rows_a = pool.map(run_cell_a, tasks_a, chunksize=1)
            print(f"part A done: {len(rows_a)} scenarios in {time.time() - start:.0f}s", flush=True)
            rows_b = collect_b(pool.map(run_cell_b, tasks_b, chunksize=1))
    else:
        rows_a = [run_cell_a(t) for t in tasks_a]
        print(f"part A done: {len(rows_a)} scenarios in {time.time() - start:.0f}s", flush=True)
        rows_b = collect_b([run_cell_b(t) for t in tasks_b])
    n_b = len({(t["donors"], t["accuracy"], t["icc"]) for t in tasks_b})
    cfg = {"grid": args.grid, "seed": args.seed, "workers": args.workers, "n_boot_a": args.n_boot,
           "reps_a": grid["reps_a"], "reps_b": grid["reps_b"], "n_boot_b": grid["n_boot_b"],
           "cells_b": grid["cells_b"], "part": args.part, "donors": sorted(only) or list(grid["donors"]),
           "accuracy": sorted(only_acc) or list(grid["accuracy"]),
           "scenarios_a": len(tasks_a), "scenarios_b": n_b, "scenarios_a_full": full[0],
           "scenarios_b_full": full[1], "seconds": round(time.time() - start, 1),
           "bradley_liberal_range": BRADLEY}
    if rows_a:
        _write(args.output / "coverage_per_class.tsv", rows_a)
    if rows_b:
        _write(args.output / "coverage_summary_metrics.tsv", rows_b)
    (args.output / "coverage_config.json").write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
    if (len(tasks_a), n_b) == full:
        (args.output / "coverage_report.md").write_text(report(rows_a, rows_b, cfg), encoding="utf-8")
        print(f"done in {cfg['seconds']}s: {args.output / 'coverage_report.md'}")
    else:
        print(f"partial run done in {cfg['seconds']}s ({len(tasks_a)} of {full[0]} per-class and {n_b} of "
              f"{full[1]} summary scenarios); combine the parts with --merge")
    return 0


if __name__ == "__main__":
    sys.exit(main())
