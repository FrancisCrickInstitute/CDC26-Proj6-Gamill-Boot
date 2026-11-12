# Cost eval

A simple, reusable eval for what an agent run used: **tokens** (the main measure), plus turns and tool
calls. It reads the run's Claude Code session log, records the raw numbers, and gives each one a level
from 1 to 5.

## Files

| File | What it is |
|---|---|
| `cost.py` | The eval. Standard-library Python 3.9+, nothing to install |
| `cost_config.json` | All settings: folders, limits, levels |
| `RUBRIC_cost.md` | What the measures and levels mean: paste into the team's rubric |
| `README.md` | This file |

## How to run it

1. Copy one session log per run into the inputs folder, named after the run, e.g. `inputs/run_1.jsonl`.
2. Run `python3 cost.py` (or `python3 cost.py --config path/to/other_config.json`).
3. Read the table it prints, or the full results in `outputs/cost_results.json`.

```
run                         total_tokens          turns     tool_calls
run_1                       2,150,000 L5          64 L5          88 L5
run_2                       3,900,000 L3          97 L4         151 L3
```

`L5` is the level. `OVER LIMIT` appears after a number if it's over a limit you've set.

## Input: the logs

Each `.jsonl` file in `inputs_dir` is one run. The file name, without `.jsonl`, becomes the run name.

The logs are the session files Claude Code saves automatically, one per session:

```
~/.claude/projects/<project folder name>/<session id>.jsonl
```

The project folder name is the folder the session ran in, with `/` replaced by `-`. The newest file is
usually the latest session. Copy it into `inputs_dir` and rename it after the run, because session IDs
aren't meaningful names.

The eval only reads lines with `"type": "assistant"`, which are the model's responses. Each
`tool_use` block in them counts as a tool call, and their `usage` gives the tokens. One response is
spread over several lines that repeat the same message `id` and the same usage, so the eval counts
tokens once per response. Counting every line would multiply the total by about three. If the log
format ever changes, `measure()` in `cost.py` is the only code to update.

## Output: `cost_results.json`

One file with every run's raw numbers and evals, plus averages across runs:

```json
{
  "evaluated_at": "2026-11-12T11:00:00+00:00",
  "runs": {
    "run_1": {
      "log_file": "run_1.jsonl",
      "raw": {
        "total_tokens": 2150000,
        "input_tokens": 41000,
        "output_tokens": 38000,
        "cache_creation_input_tokens": 210000,
        "cache_read_input_tokens": 1861000,
        "turns": 64,
        "tool_calls": 88,
        "tool_calls_by_tool": {"Bash": 52, "Read": 21, "Write": 9, "Skill": 6},
        "unreadable_lines": 0
      },
      "evals": {
        "total_tokens": {"level": 5, "limit": null, "within_limit": null},
        "turns": {"level": 5, "limit": null, "within_limit": null},
        "tool_calls": {"level": 5, "limit": null, "within_limit": null}
      }
    }
  },
  "across_runs": {
    "total_tokens": {"mean": 3025000, "min": 2150000, "max": 3900000},
    "turns": {"mean": 80.5, "min": 64, "max": 97},
    "tool_calls": {"mean": 119.5, "min": 88, "max": 151}
  }
}
```

- **`raw`:** the numbers measured from the log.
  - `turns` is the number of model responses.
  - `unreadable_lines` should be 0. If it isn't, the log is damaged (e.g. a half-written last line
    from a crash) or isn't a session log.
- **`evals`:** the level (1 to 5) for each measure, and whether it's within its limit. `null` means no
  limit is set.
- **`across_runs`:** mean, min and max over all runs in `inputs_dir`.

## Settings: `cost_config.json`

| Setting | What it does |
|---|---|
| `inputs_dir` | Folder of `.jsonl` logs. A relative path is relative to the config file |
| `outputs_dir` | Folder `cost_results.json` is written to |
| `limits` | A hard limit per measure. `null` = no limit |
| `levels` | `[min, max]` for `level_5`, `level_4`, `level_3` and `level_2` per measure, or `null` for no levels |
| `prices_usd_per_mtok` | Optional. `{model: {input, output, cache_read}}` in USD per million tokens. Adds `estimated_cost` to each run |
| `cache_write_multipliers` | Needed with prices. Cache-write price as a multiple of the input price: `{"5m": 1.25, "1h": 2.0}` |

### Estimated cost

With prices set, each run also gets `estimated_cost`: what its tokens would cost at API list prices,
per model and per token type, from `raw.tokens_by_model`. It is for comparing runs only. It isn't
levelled, and runs on a prepaid plan aren't billed this way. Cache writes are priced by lifetime,
because Claude Code mostly writes to the 1-hour cache (2× input price), not the 5-minute one (1.25×).
A model with no price is listed in `unpriced_models` and left out of the total. Prices were set on
2026-11-03; check them when a new model is used.

```json
"estimated_cost": {
  "total_usd": 10.28,
  "by_model": {"claude-opus-5-5": {"usd": 10.2754, "breakdown": {
    "output": {"tokens": 151330, "usd_per_mtok": 20.0, "usd": 3.0266}, "...": {}}}},
  "unpriced_models": []
}
```

The ADscape app (`frontend/`) runs this module on every run in `docs/evaluations/` and shows the
estimate, with this breakdown and the levels, on the Single Paper Analysis tab.

No limits are set yet. If you want them, here are some suggested values to start from: `total_tokens`
`5000000`, `turns` `300`, `tool_calls` `400`.

Mistakes in the config stop the eval with a message saying exactly what's wrong. That includes a
misspelt measure, a `min` above its `max`, or a level range that doesn't contain the one above it.

### Levels

```json
"turns": {
  "level_5": [50, 85],
  "level_4": [40, 110],
  "level_3": [30, 135],
  "level_2": [20, 160]
}
```

A run gets the highest level whose range contains its value, so 70 turns is level 5, 100 is level 4,
and 25 is level 2. **Level 1 is anything outside the `level_2` range** (here, under 20 or over 160),
so it doesn't need numbers of its own. Each range must contain the one above it, and end values count
as inside. Ranges can reach further on one side than the other, so too few and too many can be
marked down at different rates.

**The current level numbers are placeholders.** Once you have about 10 runs a person agrees are good,
set `level_5` to cover them, then widen each lower level from there.

## Things to know

- **Cache reads dominate the token count.** They're usually over 90% of `total_tokens`, because each
  response re-reads the conversation so far. Every token type is in `raw`, so it's worth agreeing as a
  team whether the levels should be judged on the total or on fresh tokens only.
- **Subagents:** if a run uses subagents, check that their work appears in the session file you copy.
  If Claude Code stores it in separate files, those tokens won't be counted.
- **Results are overwritten** each time the eval runs. Copy `cost_results.json` if you want a history.

## Using it in another eval

Copy `cost.py` and `cost_config.json` into that eval's folder, then set `inputs_dir` and `outputs_dir`
in the config. It doesn't depend on any other file. To call it from Python instead of the command line:

```python
import cost
results = cost.evaluate(cost.load_config("cost_config.json"))
```
