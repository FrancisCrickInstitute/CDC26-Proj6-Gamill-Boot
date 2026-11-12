# Cost eval

A simple, reusable eval for what an agent run used: **tokens** (the main measure), plus turns and tool
calls. It reads the run's Claude Code session log, records the raw numbers, and gives each one a level
from 1 to 5. It also reports how many tool calls failed and how many tokens went on dealing with them.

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
run                         total_tokens          turns     tool_calls     errors (error turn tokens)
run_1                       2,150,000 L5          64 L5          88 L5                3 (98,000, 4.6%)
run_2                       3,900,000 L3          97 L4         151 L3                0 (0, 0.0%)
```

`L5` is the level. `OVER LIMIT` appears after a number if it's over a limit you've set. The last
column is the number of failed tool calls, then the tokens spent dealing with them and their share of
the run's tokens (see [Errors](#errors)).

## Input: the logs

Each `.jsonl` file in `inputs_dir` is one run. The file name, without `.jsonl`, becomes the run name.

The logs are the session files Claude Code saves automatically, one per session:

```
~/.claude/projects/<project folder name>/<session id>.jsonl
```

The project folder name is the folder the session ran in, with `/` replaced by `-`. The newest file is
usually the latest session. Copy it into `inputs_dir` and rename it after the run, because session IDs
aren't meaningful names.

The eval reads two kinds of line:
- **`"type": "assistant"`** lines are the model's responses. Each `tool_use` block in them counts as
  a tool call, and their `usage` gives the tokens. One response is spread over several lines that
  repeat the same message `id` and the same usage, so the eval counts tokens once per response.
  Counting every line would multiply the total by about three.
- **`"type": "user"`** lines carry tool results back to the model. A result marked
  `"is_error": true` is a failed tool call.

If the log format ever changes, `measure()` in `cost.py` is the only code to update.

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
        "errors": {
          "error_tool_calls": 3,
          "error_rate": 0.0341,
          "error_turns": 3,
          "error_turn_tokens": 98000,
          "error_turn_share": 0.0456,
          "by_kind": {"command_failed": 2, "permission_denied": 1, "tool_rejected": 0, "other": 0},
          "by_tool": {"Bash": 3}
        },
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
    "total_tokens": {"mean": 3025000, "sd": 1237436.9, "cv": 0.409, "min": 2150000, "max": 3900000},
    "turns": {"mean": 80.5, "sd": 23.3, "cv": 0.29, "min": 64, "max": 97},
    "tool_calls": {"mean": 119.5, "sd": 44.5, "cv": 0.373, "min": 88, "max": 151},
    "error_tool_calls": {"mean": 1.5, "sd": 2.1, "cv": 1.414, "min": 0, "max": 3},
    "error_turn_tokens": {"mean": 49000, "sd": 69296.5, "cv": 1.414, "min": 0, "max": 98000}
  }
}
```

- **`raw`:** the numbers measured from the log.
  - `turns` is the number of model responses.
  - `errors` is explained in [Errors](#errors) below.
  - `unreadable_lines` should be 0. If it isn't, the log is damaged (e.g. a half-written last line
    from a crash) or isn't a session log.
- **`evals`:** the level (1 to 5) for each measure, and whether it's within its limit. `null` means no
  limit is set.
- **`across_runs`:** a summary over all runs in `inputs_dir` (see [Consistency across runs](#consistency-across-runs)).

## Consistency across runs

`across_runs` summarises each measure over all the runs in `inputs_dir`:

| Field | Meaning |
|---|---|
| `mean` | The average |
| `sd` | Standard deviation: how far runs typically are from the average, in the measure's own units |
| `cv` | Coefficient of variation: `sd` ÷ `mean`. 0.1 means runs typically differ by about 10%. It has no units, so measures can be compared: a lower `cv` is more consistent |
| `min`, `max` | The lowest and highest run |

To measure how consistent the pipeline is, **put only repeats of the same task on the same input in
one inputs folder**, and use a separate folder (and config) for each set of repeats. Mixing different
tasks would measure how different the tasks are, not how consistent the pipeline is.

- `sd` is the sample standard deviation, so it needs at least 2 runs. With 1 run, `sd` and `cv` are `null`.
- `cv` is `null` when the mean is 0, e.g. no run had any errors.
- With only 3 to 5 repeats these numbers are a rough guide, so look at `min` and `max` too.
- Expect tokens to vary more than turns or tool calls. A run that takes a few extra turns re-reads a
  longer conversation each time, which multiplies the token difference.
- Errors are usually 0 with the occasional few, so their `sd` and `cv` jump around and say little.

## Errors

A failed tool call is one whose result the log marks `"is_error": true`. After a failure, the model's
next response is spent reading the error and dealing with it. That response is the **error turn**,
and its tokens are ones that wouldn't have been used if the call had worked.

| Field | Meaning |
|---|---|
| `error_tool_calls` | Number of failed tool calls |
| `error_rate` | `error_tool_calls` ÷ `tool_calls` |
| `error_turns` | Number of responses spent dealing with errors. Several calls failing in one batch share one error turn, so this can be lower than `error_tool_calls` |
| `error_turn_tokens` | Total tokens of those responses: the extra usage caused by the errors |
| `error_turn_share` | `error_turn_tokens` ÷ `total_tokens` |
| `by_kind` | Failed calls by kind (below). Every kind is always listed, even at 0 |
| `by_tool` | Failed calls by tool |

| Kind | Error message starts with or contains | Meaning |
|---|---|---|
| `command_failed` | `Exit code N` | A shell command ended with a non-zero exit code |
| `permission_denied` | "permission" … "denied" | Blocked by permissions. Not a mistake as such, but the agent tried something it isn't allowed to do |
| `tool_rejected` | `<tool_use_error>` | The tool refused the call, e.g. editing a file the agent hadn't read first |
| `other` | anything else | Look at the log to see what happened |

Errors are reported as raw numbers only: they have no levels or limits and aren't in the rubric,
because a good run should have none. Two things to know:
- **`error_turn_tokens` is an estimate.** The error turn is mostly the cost of re-reading the
  conversation so far, so the same error costs more later in a run. The turn may also do some new
  work alongside handling the error. An error on the very last line of a log has no error turn, so it
  adds no tokens.
- **Some failures aren't counted.** A command whose error is hidden by a pipe (e.g. `cmd | tail`)
  is reported to the model as a success, so the log doesn't mark it as an error.

## Settings: `cost_config.json`

| Setting | What it does |
|---|---|
| `inputs_dir` | Folder of `.jsonl` logs. A relative path is relative to the config file |
| `outputs_dir` | Folder `cost_results.json` is written to |
| `limits` | A hard limit per measure. `null` = no limit |
| `levels` | `[min, max]` for `level_5`, `level_4`, `level_3` and `level_2` per measure, or `null` for no levels |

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
