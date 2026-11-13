#!/usr/bin/env python
"""STEP 00b - download the Pan-human Azimuth v1 weights with the package's own loader and record
what was fetched (path, size, sha256, md5) together with package and model metadata."""
import hashlib
import json
import os
import sys
import time

OUT = os.environ["OUT"]

import tensorflow as tf
import keras
import panhumanpy
from panhumanpy import ANNotate, ANNotate_tools
from panhumanpy.ANNotate_tools import CACHE_DIR, MODEL_URLS, InferenceTools

MODEL_VERSION = ANNotate.model_version_default
print("panhumanpy", panhumanpy.__version_full__, "| default model version", MODEL_VERSION)
print("tensorflow", tf.__version__, "| keras", keras.__version__, "| python", sys.version.split()[0])
print("CACHE_DIR", CACHE_DIR)
print("GPUs visible:", tf.config.list_physical_devices("GPU"))

tools = InferenceTools("supervised", MODEL_VERSION)
t0 = time.time()
model = tools.load_inference_model()  # downloads from Zenodo on first use
print(f"load_inference_model: {time.time() - t0:.1f}s")

weights = CACHE_DIR / MODEL_VERSION / "inference_model" / "inference_model.keras"


def digest(path, algo):
    h = hashlib.new(algo)
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 24), b""):
            h.update(block)
    return h.hexdigest()


def pkg_file(*parts):
    p = tools._version_path
    for part in parts:
        p = p / part
    return str(p)


bundled = {
    "inference_encoders.pkl": pkg_file("inference_encoders", "inference_encoders.pkl"),
    "inference_feature_panel.txt": pkg_file("inference_feature_panel", "inference_feature_panel.txt"),
    "cell_ontology_map.csv": pkg_file("cell_ontology_map", "cell_ontology_map.csv"),
    "panhuman_annotate_broad.csv": pkg_file("postprocessing", "panhuman_annotate_broad.csv"),
    "panhuman_annotate_medium.csv": pkg_file("postprocessing", "panhuman_annotate_medium.csv"),
    "panhuman_annotate_fine.csv": pkg_file("postprocessing", "panhuman_annotate_fine.csv"),
    "ANNotate.py": ANNotate.__file__,
    "ANNotate_tools.py": ANNotate_tools.__file__,
}

meta = tools.load_model_meta()
panel = tools.load_inference_feature_panel()
encoders = tools.load_inference_encoders()

info = {
    "panhumanpy_version": panhumanpy.__version__,
    "panhumanpy_version_name": panhumanpy.__version_name__,
    "model_version": MODEL_VERSION,
    "model_meta": meta,
    "model_url": MODEL_URLS[MODEL_VERSION],
    "weights_path": str(weights),
    "weights_bytes": os.path.getsize(weights),
    "weights_sha256": digest(weights, "sha256"),
    "weights_md5": digest(weights, "md5"),
    "bundled_files_sha256": {k: digest(v, "sha256") for k, v in bundled.items()},
    "feature_panel_size": len(panel),
    "n_classes_per_level": [len(e.classes_) for e in encoders],
    "model_input_shape": [list(map(lambda d: None if d is None else int(d), i.shape)) for i in model.inputs],
    "model_n_outputs": len(model.outputs),
    "model_n_params": int(model.count_params()),
    "python": sys.version.split()[0],
    "tensorflow": tf.__version__,
    "keras": keras.__version__,
}
os.makedirs(os.path.join(OUT, "env"), exist_ok=True)
with open(os.path.join(OUT, "env", "model_info.json"), "w") as fh:
    json.dump(info, fh, indent=2)
print(json.dumps(info, indent=2))

brainish = ("brain", "Unassigned", "Microglia", "Astrocyte", "Oligodendrocyte")
for lvl, enc in enumerate(encoders):
    hits = [c for c in enc.classes_ if any(b in c for b in brainish)]
    print(f"level {lvl}: {len(enc.classes_)} classes; brain-related: {hits}")
