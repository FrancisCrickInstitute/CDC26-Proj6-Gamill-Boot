"""Technical eval for step 1 (cell types): is each run's cell-type output complete and correct?

Each file in run_configs_dir describes one run: where it is and where its per-cell labels are. A run
can hold one dataset or several. For every dataset in every run, the run's label for each nucleus is
compared with the authors' label for the same nucleus (read from the dataset's GEO file, set in
datasets.json). Labels on both sides are first translated into common cell-type names
(cell_type_names.json). Checks:

    per dataset:  proportions      cell-type shares compared with the authors'          level 1-5
                  cell_agreement   each nucleus's label compared with the authors'      level 1-5
    per run:      format           expected files there, unwanted ones not              pass / fail
                  markers          top marker genes include known markers               level 1-5
                  qc               QC numbers within ranges                             n in range

Results go to <outputs_dir>/technical_results.json. Settings are in technical_config.json.

    python3 technical.py                              # every run in run_configs_dir
    python3 technical.py --run runs/some_run.json     # one run (repeat --run for more)
    python3 technical.py --config other_config.json   # a different shared config

Python 3.9+. Reading .h5ad files needs h5py (on Nemo: module load Anaconda3/2024.10-1). CSV inputs
need nothing extra.
"""
import argparse
import csv
import gzip
import json
import re
import shutil
import sys
import tempfile
from collections import Counter
from datetime import datetime, timezone
from math import comb
from pathlib import Path

DEFAULT_CONFIG = Path(__file__).resolve().parent / "technical_config.json"
LEVELS = ("level_5", "level_4", "level_3", "level_2")  # level 1 = anything outside the level_2 range
LEVELLED = ("proportion_max_diff", "cell_agreement", "markers_supported_share")


def is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def resolve(base, path):
    """A path from a config: absolute paths stay as they are, relative ones are relative to base."""
    return Path(path) if Path(path).is_absolute() else (Path(base) / path)


# ---------------------------------------------------------------- settings

def load_settings(config_path=DEFAULT_CONFIG, run_paths=None):
    """Load the shared config, datasets, cell-type names, marker panel and run configs. Checks them all."""
    config_path = Path(config_path).resolve()
    base = config_path.parent
    cfg = json.loads(config_path.read_text())
    required = ("run_configs_dir", "datasets_file", "cell_type_names_file", "marker_panel_file",
                "outputs_dir", "temp_dir", "min_coverage", "markers", "qc_ranges", "levels")
    problems = [f"missing setting {k!r}" for k in required if k not in cfg]
    if problems:
        raise ValueError("; ".join(problems))
    if not (is_number(cfg["min_coverage"]) and 0 <= cfg["min_coverage"] <= 1):
        problems.append("min_coverage must be a number from 0 to 1")

    for name in LEVELLED:
        problems += level_problems(name, cfg["levels"].get(name))
    for name, r in cfg["qc_ranges"].items():
        if not (isinstance(r, list) and len(r) == 2 and all(is_number(x) for x in r) and r[0] <= r[1]):
            problems.append(f"qc_ranges.{name} must be [min, max] with min <= max")

    cfg["base"] = base
    cfg["outputs_dir"] = resolve(base, cfg["outputs_dir"])
    cfg["datasets"] = json.loads(resolve(base, cfg["datasets_file"]).read_text())
    cfg["names"] = load_names(resolve(base, cfg["cell_type_names_file"]))
    cfg["marker_panel"] = json.loads(resolve(base, cfg["marker_panel_file"]).read_text())
    for cell_type in cfg["marker_panel"]:
        if cell_type not in cfg["names"]["common"]:
            problems.append(f"marker_panel: {cell_type!r} is not a name in cell_type_names.json")
    for dataset, d in cfg["datasets"].items():
        for key in ("answer_key", "label_column", "extra_names"):
            if key not in d:
                problems.append(f"datasets.{dataset} is missing {key!r}")

    paths = [Path(p).resolve() for p in run_paths] if run_paths else sorted(resolve(base, cfg["run_configs_dir"]).glob("*.json"))
    cfg["runs"] = {}
    for p in paths:
        run = json.loads(p.read_text())
        for key in ("run_dir", "dataset", "cell_labels"):
            if key not in run:
                problems.append(f"{p.name} is missing {key!r}")
        if isinstance(run.get("dataset"), str) and run["dataset"] == "from_barcode" and \
                "(?P<dataset>" not in run.get("cell_labels", {}).get("barcode_regex", ""):
            problems.append(f"{p.name}: dataset 'from_barcode' needs a barcode_regex with a (?P<dataset>...) group")
        for name in run.get("qc", {}).get("values", {}):
            if name not in cfg["qc_ranges"]:
                problems.append(f"{p.name}: qc value {name!r} has no range in qc_ranges")
        run["run_dir"] = resolve(p.parent, run.get("run_dir", "."))
        cfg["runs"][p.stem] = run
    if problems:
        raise ValueError("\n  - " + "\n  - ".join(problems))
    return cfg


def level_problems(name, ranges):
    if not isinstance(ranges, dict) or set(ranges) != set(LEVELS):
        return [f"levels.{name} must have exactly {list(LEVELS)}"]
    for lvl in LEVELS:
        r = ranges[lvl]
        if not (isinstance(r, list) and len(r) == 2 and all(is_number(x) for x in r) and r[0] <= r[1]):
            return [f"levels.{name}.{lvl} must be [min, max] with min <= max"]
    for higher, lower in zip(LEVELS, LEVELS[1:]):
        if ranges[lower][0] > ranges[higher][0] or ranges[lower][1] < ranges[higher][1]:
            return [f"levels.{name}.{lower} must contain the whole {higher} range"]
    return []


def level(value, ranges):
    """1-5: the highest level whose [min, max] range contains value. Outside the level_2 range = 1."""
    if value is None:
        return None
    for lvl in LEVELS:
        low, high = ranges[lvl]
        if low <= value <= high:
            return int(lvl[-1])
    return 1


# ---------------------------------------------------------------- cell-type names

def load_names(path):
    data = json.loads(Path(path).read_text())
    lookup = {}
    for common, spellings in data["names"].items():
        for s in [common] + spellings:
            lookup[s.strip().lower()] = common
    return {"lookup": lookup, "common": set(data["names"]), "parents": data.get("parents", {}),
            "exclude": {s.strip().lower() for s in data.get("exclude", [])}}


def translate(label, names, extra=None):
    """A label in common-name form; "EXCLUDED" for labels to leave out; None if it isn't known."""
    raw = "" if label is None else str(label).strip()
    for key, value in (extra or {}).items():
        if key.strip().lower() == raw.lower():
            return value if value in names["common"] else "EXCLUDED"
    if raw.lower() in names["exclude"]:
        return "EXCLUDED"
    return names["lookup"].get(raw.lower())


# ---------------------------------------------------------------- reading per-cell labels (CSV or h5ad)

def find(base, pattern):
    """Files or folders matching a glob pattern; absolute patterns are allowed."""
    if Path(pattern).is_absolute():
        anchor = Path(pattern).anchor
        return sorted(Path(anchor).glob(str(Path(pattern).relative_to(anchor))))
    return sorted(Path(base).glob(pattern))


def pick(found, accepted, what, where):
    """The first accepted column name that exists (case-insensitive); "" means the unnamed first column."""
    lower = {f.lower(): f for f in found}
    for name in accepted:
        if name.lower() in lower:
            return lower[name.lower()]
    raise ValueError(f"{where}: no {what} column (looked for {accepted}; found {list(found)[:15]})")


def read_csv_cells(path, barcode_cols, label_cols):
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        b = header.index(pick(header, barcode_cols, "barcode", path.name))
        l = header.index(pick(header, label_cols, "cell-type label", path.name))
        return [(row[b], row[l]) for row in reader if len(row) > max(b, l)]


def h5ad_column(group):
    """One obs column from an h5ad file, whatever way anndata stored it."""
    import h5py
    if isinstance(group, h5py.Dataset):
        if "categories" in group.attrs:  # AnnData < 0.7: codes here, names in obs/__categories/<column>
            cats = [c.decode() if isinstance(c, bytes) else c for c in group.file[group.attrs["categories"]][:]]
            return [cats[c] if c >= 0 else "" for c in group[:]]
        return [x.decode() if isinstance(x, bytes) else x for x in group[:]]
    if "categories" in group:  # categorical
        cats = [c.decode() if isinstance(c, bytes) else c for c in group["categories"][:]]
        return [cats[c] if c >= 0 else "" for c in group["codes"][:]]
    if "values" in group:      # nullable strings
        return h5ad_column(group["values"])
    raise ValueError(f"unsupported column encoding {dict(group.attrs)}")


def read_h5ad_cells(path, label_cols, temp_dir):
    """(barcode, label) for every nucleus in an .h5ad (or .h5ad.gz) file. Reads only the obs table."""
    try:
        import h5py
    except ImportError:
        raise ValueError(f"{path.name}: reading .h5ad needs h5py (on Nemo: module load Anaconda3/2024.10-1)")
    with tempfile.TemporaryDirectory(dir=temp_dir) as tmp:
        if str(path).endswith(".gz"):  # h5py needs a real file, so unzip to a temporary copy
            plain = Path(tmp) / path.name[:-3]
            with gzip.open(path, "rb") as src, open(plain, "wb") as dst:
                shutil.copyfileobj(src, dst, length=16 * 1024 * 1024)
            path_to_read = plain
        else:
            path_to_read = path
        with h5py.File(path_to_read, "r") as f:
            obs = f["obs"]
            barcodes = h5ad_column(obs[obs.attrs["_index"]])
            column = pick([k for k in obs.keys() if k != "__categories"], label_cols, "cell-type label", path.name)
            return list(zip(barcodes, h5ad_column(obs[column])))


def read_cells(path, spec, temp_dir):
    """Per-cell (barcode, label) pairs from a CSV or h5ad file, as described by spec."""
    name = path.name.lower()
    if ".h5ad" in name:
        return read_h5ad_cells(path, spec["label_column"], temp_dir)
    if ".csv" in name or ".tsv" in name:
        return read_csv_cells(path, spec.get("barcode_column", ["barcode", "cell", "cell_id", "index", ""]),
                              spec["label_column"])
    raise ValueError(f"{path.name}: expected a .csv, .csv.gz, .h5ad or .h5ad.gz file")


def split_barcode(barcode, regex):
    """(dataset or None, barcode) using an optional regex with (?P<dataset>) / (?P<barcode>) groups."""
    if not regex:
        return None, barcode
    m = re.search(regex, barcode)
    if not m:
        return None, barcode
    groups = m.groupdict()
    return groups.get("dataset"), groups.get("barcode") or barcode


# ---------------------------------------------------------------- answer keys

def load_answer_key(dataset, cfg, cache):
    """{barcode: common cell type} for a dataset, from its GEO file. Cached so each file is read once."""
    if dataset in cache:
        return cache[dataset]
    d = cfg["datasets"][dataset]
    if not d["answer_key"]:
        raise ValueError(f"no answer key set for {dataset} in datasets.json")
    files = find(cfg["base"], d["answer_key"])
    if len(files) != 1:
        raise ValueError(f"answer_key pattern for {dataset} matched {len(files)} files; it must match exactly one "
                         f"({[f.name for f in files][:5]})")
    spec = {"label_column": d["label_column"], "barcode_column": d.get("barcode_column", ["barcode", "cell", "index", ""])}
    pairs = read_cells(files[0], spec, cfg["temp_dir"])
    labels, unknown = {}, Counter()
    for barcode, label in pairs:
        _, barcode = split_barcode(barcode, d.get("barcode_regex"))
        common = translate(label, cfg["names"], d["extra_names"])
        if common is None:
            unknown[label] += 1
        elif common != "EXCLUDED":
            labels[barcode] = common
    cache[dataset] = (labels, dict(unknown.most_common()), files[0].name)
    return cache[dataset]


# ---------------------------------------------------------------- run cells, split by dataset

def run_cells_by_dataset(run, cfg):
    """{dataset: {"labels": {barcode: common}, "unknown": {...}, "excluded": n, "file": ...}}"""
    spec, mode = run["cell_labels"], run["dataset"]
    if mode == "per_file":
        sources = [(ds, find(run["run_dir"], spec["pattern"].replace("{dataset}", ds))) for ds in cfg["datasets"]]
        sources = [(ds, files) for ds, files in sources if files]
    else:
        files = find(run["run_dir"], spec["pattern"])
        sources = [(None, files)] if files else []
    if not sources:
        raise ValueError(f"no per-cell label file matching {spec['pattern']}")

    out = {}
    for fixed_dataset, files in sources:
        if len(files) > 1:
            raise ValueError(f"cell label pattern matched {len(files)} files ({[f.name for f in files][:5]}); make it match one")
        for barcode, label in read_cells(files[0], spec, cfg["temp_dir"]):
            ds, barcode = split_barcode(barcode, spec.get("barcode_regex"))
            ds = fixed_dataset or (mode if mode not in ("from_barcode", "per_file") else ds) or "unknown_dataset"
            entry = out.setdefault(ds, {"labels": {}, "unknown": Counter(), "excluded": 0,
                                        "file": str(files[0].relative_to(run["run_dir"]))})
            common = translate(label, cfg["names"], run.get("extra_names"))
            if common is None:
                entry["unknown"][label] += 1
            elif common == "EXCLUDED":
                entry["excluded"] += 1
            else:
                entry["labels"][barcode] = common
    return out


# ---------------------------------------------------------------- per-dataset checks

def adjusted_rand_index(pairs):
    n = len(pairs)
    if n < 2:
        return None
    joint = sum(comb(c, 2) for c in Counter(pairs).values())
    rows = sum(comb(c, 2) for c in Counter(a for a, _ in pairs).values())
    cols = sum(comb(c, 2) for c in Counter(b for _, b in pairs).values())
    expected = rows * cols / comb(n, 2)
    max_index = (rows + cols) / 2
    return round((joint - expected) / (max_index - expected), 4) if max_index != expected else 1.0


def coarsen(label, author_types, parents):
    """If the authors don't use this cell type but do use its parent, compare at the parent level."""
    if label not in author_types and parents.get(label) in author_types:
        return parents[label]
    return label


def check_dataset(run_entry, key_labels, cfg):
    if not key_labels:
        raise ValueError("no usable author labels in the answer key (all unknown or excluded)")
    if not run_entry["labels"]:
        raise ValueError("no usable run labels (all unknown or excluded)")
    author_types = set(key_labels.values())
    run_labels = {b: coarsen(l, author_types, cfg["names"]["parents"]) for b, l in run_entry["labels"].items()}

    # Proportions: each side's share of its own nuclei, compared for cell types the authors use.
    run_counts, author_counts = Counter(run_labels.values()), Counter(key_labels.values())
    run_n, author_n = sum(run_counts.values()), sum(author_counts.values())
    per_type = {}
    for t in sorted(set(run_counts) | author_types, key=lambda t: -author_counts.get(t, 0)):
        r, a = run_counts.get(t, 0) / run_n if run_n else 0, author_counts.get(t, 0) / author_n
        per_type[t] = {"run": round(r, 4), "authors": round(a, 4), "diff": round(r - a, 4), "authors_use_it": t in author_types}
    gaps = [abs(v["diff"]) for v in per_type.values() if v["authors_use_it"]]
    max_diff = round(max(gaps), 4) if gaps and run_n else None

    # Cell agreement: nuclei in both, leaving out run cell types the authors don't use.
    shared = [b for b in run_labels if b in key_labels]
    not_in_scheme = Counter(run_labels[b] for b in shared if run_labels[b] not in author_types)
    pairs = [(run_labels[b], key_labels[b]) for b in shared if run_labels[b] in author_types]
    agreement = round(sum(r == a for r, a in pairs) / len(pairs), 4) if pairs else None

    # Coverage: share of the run's labelled nuclei (excluded ones aside) that were actually compared.
    # Unknown labels on either side, unmatched barcodes and types the authors don't use all lower it.
    run_labelled = len(run_labels) + sum(run_entry["unknown"].values())
    coverage = round(len(pairs) / run_labelled, 4) if run_labelled else None

    # Proportions are only scored when enough nuclei were compared: dropped nuclei distort the shares.
    proportions = {"raw": {"max_abs_diff": max_diff, "coverage": coverage, "per_cell_type": per_type},
                   "level": level(max_diff, cfg["levels"]["proportion_max_diff"])}
    if coverage is not None and coverage < cfg["min_coverage"]:
        proportions["level"] = None
        proportions["not_scored"] = (f"coverage {coverage:.0%} is below min_coverage {cfg['min_coverage']:.0%}: "
                                     "too many nuclei were left out (unknown labels, unmatched barcodes or types the "
                                     "authors don't use) for the shares to be fair")
    per_author_type = {}
    for t, total in Counter(a for _, a in pairs).most_common():
        per_author_type[t] = {"author_nuclei": total, "same_label_in_run": round(sum(1 for r, a in pairs if a == t and r == a) / total, 4)}
    agreement_result = {
        "raw": {"run_nuclei": len(run_labels), "run_nuclei_labelled": run_labelled, "author_nuclei": len(key_labels),
                "nuclei_in_both": len(shared), "nuclei_compared": len(pairs), "coverage": coverage,
                "left_out_not_in_author_scheme": dict(not_in_scheme),
                "agreement": agreement, "ari": adjusted_rand_index(pairs), "per_author_cell_type": per_author_type,
                "mismatches_run_vs_author": {f"{r} -> {a}": n for (r, a), n in Counter(pairs).most_common() if r != a}},
        "level": level(agreement, cfg["levels"]["cell_agreement"])}
    if run_labels and not shared:
        agreement_result["error"] = "no nuclei matched between the run and the answer key: check the barcode rules"
    return proportions, agreement_result


# ---------------------------------------------------------------- per-run checks

def check_format(run):
    spec = run.get("format", {"must_exist": [], "must_not_exist": []})
    found = {p: len(find(run["run_dir"], p)) for p in spec.get("must_exist", [])}
    unwanted = {p: [str(m.relative_to(run["run_dir"])) for m in find(run["run_dir"], p)] for p in spec.get("must_not_exist", [])}
    missing = [p for p, n in found.items() if n == 0]
    present = {p: m for p, m in unwanted.items() if m}
    return {"raw": {"must_exist_matches": found, "missing": missing, "unwanted_found": present}, "passed": not missing and not present}


def check_markers_file(path, spec, cfg, extra_names):
    with (gzip.open(path, "rt") if str(path).endswith(".gz") else open(path, newline="")) as f:
        reader = csv.reader(f)
        header = next(reader)
        c = header.index(pick(header, spec["cell_type_column"], "cell type", path.name))
        g = header.index(pick(header, spec["gene_column"], "gene", path.name))
        rows = [r for r in reader if len(r) > max(c, g)]
    top_n, min_found = cfg["markers"]["top_n"], cfg["markers"]["min_found"]
    tops = {}
    for r in rows:  # rows are in rank order within each cell type
        genes = tops.setdefault(r[c], [])
        if len(genes) < top_n:
            genes.append(r[g].upper())
    per_type = {}
    for label, genes in tops.items():
        common = translate(label, cfg["names"], extra_names)
        panel = cfg["marker_panel"].get(common) if common not in (None, "EXCLUDED") else None
        if panel is None:
            per_type[label] = {"common_name": common, "supported": None, "note": "no marker panel for this cell type"}
            continue
        found = [x for x in panel if x.upper() in genes]
        per_type[label] = {"common_name": common, "found": found, "supported": len(found) >= min_found}
    judged = [v["supported"] for v in per_type.values() if v["supported"] is not None]
    share = round(sum(judged) / len(judged), 4) if judged else None
    result = {"raw": {"file": path.name, "cell_types_supported": sum(judged), "cell_types_judged": len(judged), "per_cell_type": per_type},
              "level": level(share, cfg["levels"]["markers_supported_share"])}
    if not judged:
        result["error"] = (f"couldn't judge: none of the {len(tops)} groups in {path.name} ({', '.join(list(tops)[:5])}"
                           f"{', …' if len(tops) > 5 else ''}) is a cell type with a marker panel. "
                           "If they're cluster numbers, the file is per cluster, not per cell type")
    return result


def json_field(data, dotted):
    for part in dotted.split("."):
        if not isinstance(data, dict) or part not in data:
            return None
        data = data[part]
    return data if is_number(data) else None


def check_qc_file(path, spec, cfg):
    data = json.loads(path.read_text())
    results = {}
    for name, rule in spec["values"].items():
        if "field" in rule:
            value = json_field(data, rule["field"])
        else:
            top, bottom = json_field(data, rule["numerator"]), json_field(data, rule["denominator"])
            value = round(top / bottom, 4) if top is not None and bottom else None
        low, high = cfg["qc_ranges"][name]
        results[name] = {"value": value, "range": [low, high], "within_range": None if value is None else low <= value <= high}
    return {"raw": {"file": path.name, "checks": results},
            "in_range": sum(1 for r in results.values() if r["within_range"]), "checked": len(results)}


def per_run_or_dataset(run, spec, datasets, check):
    """Run a file check once, or once per dataset if its pattern contains {dataset}."""
    if not spec:
        return {"raw": None, "error": "not configured for this run"}
    targets = datasets if "{dataset}" in spec["pattern"] else [None]
    out = {}
    for ds in targets:
        pattern = spec["pattern"].replace("{dataset}", ds) if ds else spec["pattern"]
        files = find(run["run_dir"], pattern)
        try:
            out[ds or "run"] = check(files[0]) if files else {"raw": None, "error": f"no file matching {pattern}"}
        except (ValueError, OSError, json.JSONDecodeError) as e:
            out[ds or "run"] = {"raw": None, "error": str(e)}
    return out["run"] if targets == [None] else out


# ---------------------------------------------------------------- running

def evaluate_run(run, cfg, key_cache):
    result = {"run_dir": str(run["run_dir"]), "format": check_format(run), "datasets": {}}
    try:
        by_dataset = run_cells_by_dataset(run, cfg)
    except (ValueError, OSError) as e:
        by_dataset, result["cell_labels_error"] = {}, str(e)
    for ds, entry in sorted(by_dataset.items()):
        info = {"cell_label_file": entry["file"], "excluded_nuclei": entry["excluded"],
                "unknown_labels": dict(entry["unknown"].most_common())}
        if ds not in cfg["datasets"]:
            info["error"] = f"{ds} is not in datasets.json"
        else:
            try:
                key_labels, key_unknown, key_file = load_answer_key(ds, cfg, key_cache)
                info.update(answer_key_file=key_file, answer_key_unknown_labels=key_unknown)
                info["proportions"], info["cell_agreement"] = check_dataset(entry, key_labels, cfg)
            except (ValueError, OSError) as e:
                info["error"] = str(e)
        result["datasets"][ds] = info
    datasets = list(by_dataset) or list(cfg["datasets"])
    extra = run.get("extra_names")
    result["markers"] = per_run_or_dataset(run, run.get("markers"), datasets,
                                           lambda p: check_markers_file(p, run["markers"], cfg, extra))
    result["qc"] = per_run_or_dataset(run, run.get("qc"), datasets, lambda p: check_qc_file(p, run["qc"], cfg))
    return result


def evaluate(cfg):
    cache = {}
    runs = {name: evaluate_run(run, cfg, cache) for name, run in cfg["runs"].items()}
    return {"evaluated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "runs": runs}


def short(check, fmt):
    if not check or check.get("raw") is None:
        return "error" if check and check.get("error") else "-"
    return fmt(check)


def print_table(results):
    print(f"{'run / dataset':42}{'proportions':>24}{'cell agreement (coverage)':>28}")
    for name, r in results["runs"].items():
        fmt = "ok" if r["format"]["passed"] else f"{len(r['format']['raw']['missing'])} missing"
        print(f"{name}   (format: {fmt})")
        if r.get("cell_labels_error"):
            print(f"    cell labels: {r['cell_labels_error']}")
        for ds, d in r["datasets"].items():
            prop = short(d.get("proportions"), lambda c: f"max diff {c['raw']['max_abs_diff']:.3f} "
                         + (f"L{c['level']}" if c['level'] is not None else "not scored"))
            agr = short(d.get("cell_agreement"), lambda c: f"{c['raw']['agreement']:.1%} L{c['level']} ({c['raw']['coverage']:.0%})"
                        if c['raw']['agreement'] is not None else "no overlap")
            print(f"  {ds:40}{prop:>24}{agr:>28}")
            for msg in [d.get("error"), (d.get("proportions") or {}).get("not_scored"),
                        (d.get("cell_agreement") or {}).get("error")]:
                if msg:
                    print(f"      {msg}")
            if d.get("unknown_labels"):
                print(f"      run labels not in cell_type_names.json: {list(d['unknown_labels'])[:8]}")
            if d.get("answer_key_unknown_labels"):
                print(f"      author labels not in cell_type_names.json: {list(d['answer_key_unknown_labels'])[:8]}")
        for check in ("markers", "qc"):
            c = r[check]
            items = c.items() if c.get("raw") is None and "error" not in c else [("run", c)]
            for where, v in items:
                text = v.get("error") or (f"{v['raw']['cell_types_supported']}/{v['raw']['cell_types_judged']} L{v['level']}"
                                          if check == "markers" else f"{v['in_range']}/{v['checked']} in range")
                print(f"    {check} ({where}): {text}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", default=DEFAULT_CONFIG, type=Path, help="shared config (default: technical_config.json here)")
    parser.add_argument("--run", action="append", help="evaluate only this run config (repeatable)")
    args = parser.parse_args()
    try:
        cfg = load_settings(args.config, args.run)
    except Exception as e:  # any mistake in the settings files: say what, no traceback
        sys.exit(f"Settings error: {type(e).__name__}: {e}")
    if not cfg["runs"]:
        sys.exit("No run configs found")
    results = evaluate(cfg)
    out = Path(cfg["outputs_dir"]) / "technical_results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2) + "\n")
    print_table(results)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
