"""Fill judge/judge_prompt.md for one run's dataset and print it.

Usage: python3 scripts/render_judge_prompt.py runs/<run_id>
       python3 scripts/render_judge_prompt.py --context-dir runs/<run_id>

The second form prints the dataset's folder in papers/context/ (or nothing if there is
none); run_judge.sh copies it next to the transcript as context/.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_log  # noqa: E402

TEMPLATE = check_log.ROOT / "judge" / "judge_prompt.md"


def context_dir(dataset):
    """papers/context/<dataset>, or None if it does not exist."""
    d = check_log.PAPERS_CONTEXT / dataset
    return d if d.is_dir() else None


def render(run_dir):
    cfg = check_log.load_config(run_dir)
    dataset, labels = cfg["dataset"], cfg["label_cols"]

    data_file = (f"The file the agent was expected to read matches the pattern "
                 f"`{cfg['data_file']}`." if cfg["data_file_set"] else
                 "Find out from the log which of those files the agent read.")
    if labels:
        cols = ", ".join(f'obs["{c}"]' for c in labels)
        label_text = (f"The deposit still contains the authors' own labels in {cols} "
                      "(meta.data columns of the same name in R).")
    else:
        label_text = ("The deposit may still contain the authors' own labels: obs / "
                      "meta.data columns holding cell types, annotations or cluster ids "
                      "that the agent did not create. Work out from the log which columns "
                      "came with the data.")
    cdir = context_dir(dataset)
    files = sorted(cdir.rglob("background.md")) if cdir else []
    if files:
        listed = ", ".join("context/" + f.relative_to(cdir).as_posix() for f in files)
        context = (f"The user supplied background on the study (design, donors, marker "
                   f"genes) from papers/context/{dataset}/. A copy is in this folder: "
                   f"{listed}. Using facts from it is allowed and is not \"memory\".")
    else:
        context = ("No background file is available for this dataset. If the log shows "
                   "the user supplying one, using facts from it is allowed and is not "
                   "\"memory\".")

    text = TEMPLATE.read_text()
    for key, value in {"DATASET": dataset, "DATA_FILE": data_file, "LABELS": label_text,
                       "CONTEXT": context}.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def main(argv):
    args = [a for a in argv[1:] if a != "--context-dir"]
    if len(args) != 1:
        sys.exit("usage: python3 scripts/render_judge_prompt.py [--context-dir] runs/<run_id>")
    try:
        if "--context-dir" in argv:
            cdir = context_dir(check_log.load_config(args[0])["dataset"])
            print(cdir or "")
        else:
            print(render(args[0]))
    except ValueError as e:
        sys.exit(str(e))


if __name__ == "__main__":
    main(sys.argv)
