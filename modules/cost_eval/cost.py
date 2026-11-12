"""Cost eval: how many tokens, turns and tool calls did each run use?

Every .jsonl file in inputs_dir is one run's Claude Code session log. For each run this measures the
raw numbers, gives each one a level from 1 to 5 and checks it against an optional limit. If the config
has "prices_usd_per_mtok", it also estimates what the tokens would cost at API list prices (for
information only; it is not levelled). Everything is written to <outputs_dir>/cost_results.json.
All settings are in cost_config.json.

    python3 cost.py                       # uses cost_config.json next to this file
    python3 cost.py --config other.json   # uses a different config

Standard library only (Python 3.9+). Nothing to install.
"""
import argparse
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean

DEFAULT_CONFIG = Path(__file__).resolve().parent / "cost_config.json"
METRICS = ("total_tokens", "turns", "tool_calls")
TOKEN_TYPES = ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")
LEVELS = ("level_5", "level_4", "level_3", "level_2")  # level 1 = anything outside the level_2 range
PRICE_KEYS = ("input", "output", "cache_read")  # USD per million tokens, per model
CACHE_WRITE_KEYS = ("5m", "1h")  # cache-write price = input price x this multiplier


def is_number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


# ---------------------------------------------------------------- config

def load_config(path=DEFAULT_CONFIG):
    """Read and check the config. Folder paths are relative to the config file's folder."""
    path = Path(path).resolve()
    with open(path) as f:
        cfg = json.load(f)
    problems = [f"missing setting {key!r}" for key in ("inputs_dir", "outputs_dir", "limits", "levels") if key not in cfg]
    if not problems:
        for key in ("limits", "levels"):
            if not isinstance(cfg[key], dict) or set(cfg[key]) != set(METRICS):
                problems.append(f"{key} needs exactly one entry for each of {list(METRICS)}")
    if not problems:
        for metric, limit in cfg["limits"].items():
            if limit is not None and not is_number(limit):
                problems.append(f"limits.{metric} must be a number or null")
        for metric, ranges in cfg["levels"].items():
            problems += level_problems(metric, ranges)
        problems += price_problems(cfg)
    if problems:
        raise ValueError(f"problems in {path}:\n  - " + "\n  - ".join(problems))
    for key in ("inputs_dir", "outputs_dir"):
        cfg[key] = (path.parent / cfg[key]).resolve()
    return cfg


def level_problems(metric, ranges):
    if ranges is None:
        return []
    if not isinstance(ranges, dict) or set(ranges) != set(LEVELS):
        return [f"levels.{metric} must be null or have exactly {list(LEVELS)}"]
    for name in LEVELS:
        r = ranges[name]
        if not (isinstance(r, list) and len(r) == 2 and all(is_number(x) for x in r) and r[0] <= r[1]):
            return [f"levels.{metric}.{name} must be [min, max] with min <= max"]
    for higher, lower in zip(LEVELS, LEVELS[1:]):
        if ranges[lower][0] > ranges[higher][0] or ranges[lower][1] < ranges[higher][1]:
            return [f"levels.{metric}.{lower} must contain the whole {higher} range"]
    return []


def price_problems(cfg):
    """Prices are optional; if given, every model needs input/output/cache_read and both write multipliers."""
    prices, mult = cfg.get("prices_usd_per_mtok"), cfg.get("cache_write_multipliers")
    if prices is None:
        return []
    problems = []
    if not isinstance(prices, dict):
        return ["prices_usd_per_mtok must be {model: {input, output, cache_read}}"]
    for model, p in prices.items():
        if model.startswith("_"):  # "_note" etc.
            continue
        if not isinstance(p, dict) or not all(is_number(p.get(k)) for k in PRICE_KEYS):
            problems.append(f"prices_usd_per_mtok.{model} needs numbers for {list(PRICE_KEYS)}")
    if not isinstance(mult, dict) or not all(is_number(mult.get(k)) for k in CACHE_WRITE_KEYS):
        problems.append(f"cache_write_multipliers needs numbers for {list(CACHE_WRITE_KEYS)} when prices are set")
    return problems


# ---------------------------------------------------------------- measuring and scoring

def measure(log_path):
    """Raw numbers from one Claude Code session log (one JSON message per line).

    Only "assistant" lines are used. Each is part of one model response: its tool_use blocks are tool
    calls, and its usage is that response's tokens. One response is spread over several lines that
    repeat the same message id and usage, so tokens are counted once per response.
    This is the only function that knows the log format - if the format changes, change it here.
    """
    usage_by_response, model_by_response, tools, unreadable = {}, {}, Counter(), 0
    text = Path(log_path).read_text(encoding="utf-8", errors="replace")  # logs are UTF-8 on every OS
    for line_number, line in enumerate(text.splitlines()):
        if not line.strip():
            continue
        try:
            m = json.loads(line)
        except json.JSONDecodeError:
            m = None
        if not isinstance(m, dict):
            unreadable += 1  # e.g. a half-written last line from a session that crashed
            continue
        if m.get("type") != "assistant":
            continue
        msg = m.get("message") or {}
        content = msg.get("content")
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                tools[block.get("name", "")] += 1
        response = msg.get("id") or f"line {line_number}"
        usage_by_response.setdefault(response, {})
        if msg.get("usage"):
            usage_by_response[response] = msg["usage"]
        if msg.get("model"):
            model_by_response[response] = msg["model"]

    tokens = {k: sum(u.get(k) or 0 for u in usage_by_response.values()) for k in TOKEN_TYPES}

    # Tokens per model, with cache writes split by cache lifetime (they are priced differently).
    # Logs without the split count every write as 5-minute.
    by_model = {}
    for response, u in usage_by_response.items():
        if not u:
            continue
        model = model_by_response.get(response, "unknown")
        m = by_model.setdefault(model, {k: 0 for k in (*TOKEN_TYPES, "cache_write_5m_tokens", "cache_write_1h_tokens")})
        for k in TOKEN_TYPES:
            m[k] += u.get(k) or 0
        split = u.get("cache_creation") if isinstance(u.get("cache_creation"), dict) else {}
        write_1h = split.get("ephemeral_1h_input_tokens") or 0
        m["cache_write_1h_tokens"] += write_1h
        m["cache_write_5m_tokens"] += (u.get("cache_creation_input_tokens") or 0) - write_1h

    return {
        "total_tokens": sum(tokens.values()),
        **tokens,
        "turns": len(usage_by_response),
        "tool_calls": sum(tools.values()),
        "tool_calls_by_tool": dict(tools.most_common()),
        "tokens_by_model": by_model,
        "unreadable_lines": unreadable,  # should be 0; if not, the log is damaged or not a session log
    }


def estimate_cost(raw, cfg):
    """Estimated USD for one run's tokens at the list prices in cfg, or None if no prices are set.

    Cost per model = input x input price + output x output price + cache reads x cache_read price
    + 5-minute cache writes x input price x 5m multiplier + 1-hour writes x input price x 1h multiplier.
    Models with no price are listed in "unpriced_models" and left out of the total.
    """
    prices, mult = cfg.get("prices_usd_per_mtok"), cfg.get("cache_write_multipliers")
    if not prices:
        return None
    by_model, unpriced = {}, []
    for model, t in raw.get("tokens_by_model", {}).items():
        p = prices.get(model)
        if p is None:
            unpriced.append(model)
            continue
        lines = {
            "input": (t["input_tokens"], p["input"]),
            "output": (t["output_tokens"], p["output"]),
            "cache_write_5m": (t["cache_write_5m_tokens"], p["input"] * mult["5m"]),
            "cache_write_1h": (t["cache_write_1h_tokens"], p["input"] * mult["1h"]),
            "cache_read": (t["cache_read_input_tokens"], p["cache_read"]),
        }
        breakdown = {
            name: {"tokens": n, "usd_per_mtok": round(rate, 4), "usd": round(n * rate / 1e6, 4)} for name, (n, rate) in lines.items()
        }
        by_model[model] = {"usd": round(sum(b["usd"] for b in breakdown.values()), 4), "breakdown": breakdown}
    return {
        "total_usd": round(sum(m["usd"] for m in by_model.values()), 2),
        "by_model": by_model,
        "unpriced_models": unpriced,
    }


def level(value, ranges):
    """1-5: the highest level whose [min, max] range contains value. Outside the level_2 range = 1."""
    if value is None or ranges is None:
        return None
    for name in LEVELS:
        low, high = ranges[name]
        if low <= value <= high:
            return int(name[-1])
    return 1


def evaluate(cfg):
    runs = {}
    for log in sorted(Path(cfg["inputs_dir"]).glob("*.jsonl")):
        raw = measure(log)
        evals = {}
        for metric in METRICS:
            value, limit = raw[metric], cfg["limits"][metric]
            evals[metric] = {
                "level": level(value, cfg["levels"][metric]),
                "limit": limit,
                "within_limit": None if limit is None else value <= limit,
            }
        runs[log.stem] = {"log_file": log.name, "raw": raw, "evals": evals, "estimated_cost": estimate_cost(raw, cfg)}

    across = {}
    for metric in METRICS:
        values = [r["raw"][metric] for r in runs.values()]
        across[metric] = {"mean": round(mean(values), 1), "min": min(values), "max": max(values)} if values else None

    return {"evaluated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "runs": runs, "across_runs": across}


# ---------------------------------------------------------------- command line

def print_table(results):
    print(f"{'run':40}" + "".join(f"{m:>24}" for m in METRICS) + f"{'est. cost':>14}")
    for name, r in results["runs"].items():
        cells = []
        for metric in METRICS:
            e = r["evals"][metric]
            text = f"{r['raw'][metric]:,}"
            text += f" L{e['level']}" if e["level"] is not None else ""
            text += " OVER LIMIT" if e["within_limit"] is False else ""
            cells.append(f"{text:>24}")
        est = r.get("estimated_cost")
        cells.append(f"{'~$' + format(est['total_usd'], ',.2f'):>14}" if est else "")
        warning = f"   ({r['raw']['unreadable_lines']} unreadable lines)" if r["raw"]["unreadable_lines"] else ""
        print(f"{name:40}" + "".join(cells) + warning)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", default=DEFAULT_CONFIG, type=Path, help="config file (default: cost_config.json here)")
    args = parser.parse_args()
    try:
        cfg = load_config(args.config)
    except Exception as e:  # any mistake in the config: say what and where, no traceback
        sys.exit(f"Config error: {type(e).__name__}: {e}")

    results = evaluate(cfg)
    if not results["runs"]:
        sys.exit(f"No .jsonl logs found in {cfg['inputs_dir']}")
    out = Path(cfg["outputs_dir"]) / "cost_results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2) + "\n")
    print_table(results)
    print(f"\nWrote {out}")


if __name__ == "__main__":
    main()
