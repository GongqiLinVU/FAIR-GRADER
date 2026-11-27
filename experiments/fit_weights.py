"""Run with python -m experiments.fit_weights calibration.csv evaluation.csv."""
import argparse
import json
import pandas as pd
import numpy as np
from fair_grader.mcda import CRITERIA, TABLE_II, scores, weighted
from fair_grader.pgd import fit


def read(path):
    frame = pd.read_csv(path, dtype={"project_id": str})
    required = ["project_id", *CRITERIA, "expert_total"]
    missing = set(required) - set(frame.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    ids = frame.project_id.str.strip()
    if frame.empty or ids.isna().any() or ids.eq("").any() or ids.duplicated().any():
        raise ValueError("Expected unique nonempty project identifiers")
    return set(ids), scores(frame[list(CRITERIA)]), scores(frame.expert_total)


def compare(calibration, evaluation):
    train_ids, x, y = read(calibration)
    test_ids, test_x, test_y = read(evaluation)
    if train_ids & test_ids:
        raise ValueError("Calibration and evaluation project IDs overlap")
    model = fit(x, y)
    return dict(calibration_n=len(x), evaluation_n=len(test_x), weights=model.weights.tolist(),
                updates=len(model.losses)-1, stop=model.stop, calibration_mse=model.losses[-1],
                evaluation_mse={label: float(np.mean((weighted(test_x, w)-test_y)**2))
                                for label, w in [("table_ii", TABLE_II), ("pgd", model.weights)]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("calibration")
    parser.add_argument("evaluation")
    args = parser.parse_args()
    print(json.dumps(compare(args.calibration, args.evaluation), indent=2))
