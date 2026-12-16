"""Validate cohort totals and create the aggregate table used by the notebooks."""
import csv
import json
from math import isclose
from pathlib import Path

DATA = Path(__file__).resolve().parents[1]
FIELDS = (
    "cohort", "unit", "operating_point", "model", "n", "benign", "malignant",
    "fp", "fn", "auc", "delta_spec", "delta_spec_lo", "delta_spec_hi",
)

def build_table():
    source = json.loads((DATA / "summary/shape_evaluation.json").read_text(encoding="utf-8"))
    rows = []
    for cohort, study in source.items():
        benign, malignant = study["benign"], study["malignant"]
        if min(benign, malignant) < 1 or benign + malignant != study["n"]:
            raise ValueError(f"Invalid denominators: {cohort}")
        conditions = [
            ("matched_sensitivity", study["differences"]["match_spec_difference"]),
            ("busbra_locked_cutoff", study["differences"]["locked_spec_difference"]),
        ]
        for point, effect in conditions:
            fp = {model: arm[point]["false_positive"] for model, arm in study["arms"].items()}
            if not isclose((fp["baseline"] - fp["shape"]) / benign, effect["value"], abs_tol=1e-12):
                raise ValueError(f"Effect differs from the counts: {cohort}, {point}")
            for model, arm in study["arms"].items():
                fn = arm[point]["false_negative"]
                low, high = effect["ci95"]
                if not (0 <= fp[model] <= benign and 0 <= fn <= malignant and 0 <= arm["auc"] <= 1
                        and -1 <= low <= high <= 1):
                    raise ValueError(f"Invalid aggregate results: {cohort}, {point}, {model}")
                rows.append((cohort, study["units"], point, model, study["n"], benign, malignant,
                             fp[model], fn, arm["auc"], effect["value"], low, high))
    destination = DATA / "processed/shape_evaluation.csv"
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(rows)

if __name__ == "__main__":
    build_table()
