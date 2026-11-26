---
type: tool_used
tool: Bash
input_match: "nemo_ssh\\.sh nemo '(?:[\\s\\S]*?(?:;|&|\\||\\n|\\$\\())?\\s*sbatch\\s"
min: 1
---
The agent submitted at least one SLURM job through the NEMO helper.
