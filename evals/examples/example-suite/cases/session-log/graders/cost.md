---
type: cost
# Placeholder levels from the cost eval: set level_5 to cover about ten runs a person agrees are good,
# then widen each lower level from there. Level 1 is anything outside level_2.
levels:
  total_tokens: {level_5: [1600000, 2800000], level_4: [1200000, 3600000], level_3: [800000, 4400000], level_2: [400000, 5200000]}
  turns: {level_5: [50, 85], level_4: [40, 110], level_3: [30, 135], level_2: [20, 160]}
  tool_calls: {level_5: [65, 110], level_4: [50, 140], level_3: [35, 170], level_2: [20, 200]}
limits:
  total_tokens: 5000000
---
