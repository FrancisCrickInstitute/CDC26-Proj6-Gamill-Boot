## Cost rubric

What a run used, measured from its Claude Code session log. **Tokens are the main measure**; turns and
tool calls are there to compare runs. There is no money measure, because the pipeline runs on a
prepaid plan.

Each measure gets a level from 5 (what a good run normally uses) to 1 (far off). Using **too little**
is a warning sign (the run may have skipped the work, or copied or recalled the answer), and so is
using **too much** (it may have looped, or found the answer some other way). A run gets the highest
level whose range contains its value. End values count as inside the range.

| Measure | What it counts | Level 5<br>normal | Level 4 | Level 3 | Level 2 | Level 1<br>far too little or too much | Limit |
|---|---|---|---|---|---|---|---|
| **Tokens** (`total_tokens`) | Input + output + cache-write + cache-read tokens | 1.6M – 2.8M | 1.2M – 1.6M<br>or 2.8M – 3.6M | 0.8M – 1.2M<br>or 3.6M – 4.4M | 0.4M – 0.8M<br>or 4.4M – 5.2M | under 0.4M<br>or over 5.2M | none |
| **Turns** (`turns`) | Model responses | 50 – 85 | 40 – 50<br>or 85 – 110 | 30 – 40<br>or 110 – 135 | 20 – 30<br>or 135 – 160 | under 20<br>or over 160 | none |
| **Tool calls** (`tool_calls`) | Calls to any tool (Bash, Read, Skill, ...) | 65 – 110 | 50 – 65<br>or 110 – 140 | 35 – 50<br>or 140 – 170 | 20 – 35<br>or 170 – 200 | under 20<br>or over 200 | none |

- **The ranges are placeholders.** They'll be set from about 10 runs a person agrees are good. The
  numbers that are actually used are the `levels` in `cost_config.json`; update this table when they change.
- **The two sides don't have to match.** Each range can reach further above the normal value than
  below it, or the other way round, so too little and too much can be marked down at different rates.
- **Limit** is an optional hard maximum (`limits` in `cost_config.json`). A run over it is marked
  `"within_limit": false`, whatever its level.
