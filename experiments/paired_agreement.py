"""Compare absolute grading errors with a paired project bootstrap."""
import argparse
import json
from pathlib import Path

import numpy as np

from experiments.audit import BASE, read_scores

N_RESAMPLES = 20_000
SEED = 2026


def compare(path):
    scores = read_scores(path)
    reference = scores[BASE]
    static_error = (scores["GPT-4_grader/SKG"] - reference).abs()
    hybrid_error = (scores["FAIR-GRADER"] - reference).abs()
    differences = (hybrid_error - static_error).to_numpy(dtype=float)

    rng = np.random.default_rng(SEED)
    resampled_differences = rng.choice(
        differences, size=(N_RESAMPLES, len(differences)), replace=True
    )
    lower, upper = np.quantile(resampled_differences.mean(axis=1), [0.025, 0.975])
    return {
        "projects": len(differences),
        "static_mae": float(static_error.mean()),
        "hybrid_mae": float(hybrid_error.mean()),
        "hybrid_minus_static_mae": float(differences.mean()),
        "percentile_ci_95": [float(lower), float(upper)],
        "hybrid_lower_error_projects": int((differences < 0).sum()),
        "equal_error_projects": int((differences == 0).sum()),
        "hybrid_higher_error_projects": int((differences > 0).sum()),
        "resamples": N_RESAMPLES,
        "seed": SEED,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.workbook), indent=2))
