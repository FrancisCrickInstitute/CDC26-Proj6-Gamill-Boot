---
session: ses_e2fcd48cbffePcRb3ZwQo0Jd83
message: 1186
dispatched: 2026-11-13T09:40Z
agent: general
description: Concordance build: NEMO disk warning
background: True
follow_up_to: ses_e2f6b6314ffeL1MMwyRabBhMXd
---
Four facts about NEMO that were established this morning and affect your validation runs. NEMO is reachable again (the VPN came back at about 08:39 UTC), so the validation can go ahead once your local work is done. Carry on from where you are.

1. The project fileset is nearly full: `df -h /nemo/project/proj-datachallenge` showed 7.0T used of 7.0T with 42 GB free at 09:39 UTC, and teammates are still writing multi-gigabyte objects. A write that hits the quota part-way leaves a truncated file. So keep your footprint on the share as small as you can: one virtual environment with only what the tests need (no single-cell stack beyond what the skill imports), no private `uv` download cache left behind (the launcher already points `uv` at the shared project cache), no copies of input data, and outputs that are tables and reports only. Check free space at the start of each job and stop with a clear message if it is below 10 GB. After each job, check that the files you expect are complete before trusting them. If you cannot stay under about 2 GB in total, stop and tell me.

2. Jobs with a time limit of 360 minutes or less on `ncpu` are moved by the cluster's submit filter to a reserved set of nodes that our account can use, but only if the partition is named explicitly (`--partition=ncpu`). Your limit of one hour per job already qualifies; name the partition.

3. The launcher takes the command to run from `BABS_CMD`, and from the job name if that is unset. Always set `BABS_CMD`.

4. The whole cluster is reserved for maintenance on Monday 16 November from 10:00 to 18:00. Not a concern for one-hour jobs today, but do not leave anything queued over the weekend.

One correction to something I told you earlier: I described a trap with a dependency set through the `SBATCH_DEPENDENCY` environment variable. `sbatch` does not read any such variable, so that was never a launcher problem. Pass `--dependency` on the command line if you chain jobs, as you would anyway.
