"""Extract Pan-human Azimuth's whole label vocabulary from the package's own files.

Reads `package_files/inference_encoders.pkl` (one sklearn LabelEncoder per level,
copied byte-for-byte from panhumanpy 1.0.0, model v1; sha256 recorded in
provenance.json) without importing scikit-learn: LabelEncoder is replaced by a
plain holder, so only its `classes_` array is read.

Writes `vocabulary_by_level.tsv` (level, label) and prints the class count per level,
to compare with `n_classes_per_level` in the run's model_info.json.

Run: uv run --with numpy python extract_vocabulary.py
"""

import csv
import pickle
from pathlib import Path

HERE = Path(__file__).parent


class _Holder:
    def __setstate__(self, state):
        self.__dict__.update(state)


class _Unpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module.startswith("sklearn"):
            return _Holder
        if module.startswith("numpy"):
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"refusing {module}.{name}")


def main() -> None:
    with open(HERE / "package_files" / "inference_encoders.pkl", "rb") as fh:
        obj = _Unpickler(fh).load()
    print("top-level type:", type(obj).__name__)
    if isinstance(obj, dict):
        items = list(obj.items())
    else:
        items = list(enumerate(obj, start=1))
    rows = []
    for key, enc in items:
        classes = [str(c) for c in enc.classes_]
        print(key, len(classes))
        for c in classes:
            rows.append((str(key), c))
    with open(HERE / "vocabulary_by_level.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["encoder_key", "label"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
