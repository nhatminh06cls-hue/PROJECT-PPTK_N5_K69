"""Reproduce the QAMEBI external comparison from official ZIP files."""
import argparse
from collections import defaultdict
from hashlib import file_digest, sha256
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.lesion_statistics import assess, crop_bounds, matrix, measures, score, shape, stretch, thresholds

CLASSES = {"Benign": 109, "Malignant": 123}
FEATURES = ("median", "iqr", "black")
RGB_WEIGHTS = np.array([.298936021293775, .587043074451121, .114020904255103])


def open_in_zip(z,name):
    with Image.open(BytesIO(z.read(name))) as img:
        return img.mode, np.array(img)


def decode(z, entry):
    mode, data = open_in_zip(z,entry['image'])
    if mode=='RGB' and data.dtype==np.uint8:
        equal_channels = bool(np.array_equal(data[:,:,0],data[:,:,1]) and
                              np.array_equal(data[:,:,0],data[:,:,2]))
        gray = data[:,:,0] if equal_channels else np.floor(data.astype(float) @ RGB_WEIGHTS+.5).clip(0,255).astype(np.uint8)
    elif mode=='L' and data.dtype==np.uint8:
        gray = data
        equal_channels = True
    else:
        raise ValueError(f'Unsupported image mode {mode}')
    maskmode, values = open_in_zip(z,entry['mask'])
    if maskmode=='1':
        mask = values
    elif maskmode in ('L','P') and values.ndim==2 and (set(np.unique(values))<={0,1} or set(np.unique(values))<={0,255}):
        mask = values>0
    else:
        raise ValueError(f'Mask not binary: {maskmode}')
    if gray.shape!=mask.shape or not np.any(mask):
        raise ValueError('Mask shape mismatch or empty mask')
    return gray,mask,mode,maskmode,equal_channels


def list_pairs(z,name):
    groups = defaultdict(dict)
    for filename in z.namelist():
        if filename.endswith('/'):
            continue
        pattern = rf'{name}/(\d+) {name} (Image\.bmp|Mask\.tif|Lesion\.bmp)'
        match = re.fullmatch(pattern,filename)
        assert match is not None,filename
        ident,kind = match.groups()
        assert kind not in groups[int(ident)]
        groups[int(ident)][kind] = filename
    assert set(groups)==set(range(1,CLASSES[name]+1))
    results = []
    for ident,pair in sorted(groups.items()):
        assert set(pair)=={'Image.bmp','Mask.tif','Lesion.bmp'},pair
        results.append(dict(id=f'{name}-{ident:03}', class_name=name, y=int(name=='Malignant'),
                            image=pair['Image.bmp'],mask=pair['Mask.tif']))
    return results


def load_json(name):
    return json.loads((ROOT / "data/summary" / name).read_text(encoding="utf-8"))


def load_features(input_dir):
    checksums = load_json("qamebi_sha256.json")
    rows, decoded = [], set()
    for label in CLASSES:
        name = f"{label}.zip"
        archive = input_dir / name
        with archive.open("rb") as file:
            if file_digest(file, "sha256").hexdigest() != checksums[name]:
                raise ValueError(f"Unexpected QAMEBI archive: {name}")
        with ZipFile(archive) as file:
            for entry in list_pairs(file, label):
                image, mask, *_ = decode(file, entry)
                signature = (image.shape, sha256(image.tobytes()).digest())
                if signature in decoded:
                    raise ValueError("Duplicate source image")
                decoded.add(signature)
                (x0, y0, x1, y1), _, _ = crop_bounds(mask, 20)
                low, high = thresholds(image[y0:y1+1, x0:x1+1])
                stats = measures(stretch(image[mask], low, high))
                rows.append(dict(y=entry["y"], x=[stats[f] for f in FEATURES], **shape(mask)))
    return rows


def calibration(rows, models):
    x, y = matrix(rows)
    results = {}
    for label, model in models.items():
        probabilities = 1 / (1 + np.exp(-score(x[:, :len(model["center"])], model)))
        groups = np.minimum(np.searchsorted(np.linspace(0, 1, 6), probabilities, side="right") - 1, 4)
        bins = []
        for i in range(5):
            selected = groups == i
            if selected.any():
                bins.append(dict(n=int(selected.sum()),
                                 predicted=float(probabilities[selected].mean()),
                                 observed=float(y[selected].mean())))
        results[label] = dict(brier=float(np.mean((probabilities - y)**2)),
                              mean_prediction=float(probabilities.mean()),
                              observed_prevalence=float(y.mean()), bins=bins)
    return results


def verify_results(actual, expected):
    for name in ("n", "benign", "malignant"):
        if actual[name] != expected[name]:
            raise ValueError(f"Count mismatch: {name}")
    for arm in ("baseline", "shape"):
        left, right = actual["arms"][arm], expected["arms"][arm]
        np.testing.assert_allclose(left["auc"], right["auc"], atol=1e-10, rtol=0)
        for setting in ("matched_sensitivity", "busbra_locked_cutoff"):
            for field, value in right[setting].items():
                np.testing.assert_allclose(left[setting][field], value, atol=1e-10, rtol=0)
    for name, metric in expected["differences"].items():
        for field, value in metric.items():
            np.testing.assert_allclose(actual[name][field], value, atol=1e-10, rtol=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "data/raw/QAMEBI")
    args = parser.parse_args()
    models = load_json("frozen_busbra_models.json")
    rows = load_features(args.input)
    verify_results(assess(rows, models, 91301), load_json("shape_evaluation.json")["QAMEBI"])
    print(json.dumps({"qamebi": "reproduced", "n": len(rows),
                      "calibration_descriptive": calibration(rows, models)}, indent=2))


if __name__ == "__main__":
    main()
