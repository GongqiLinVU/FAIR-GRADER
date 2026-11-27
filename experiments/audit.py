"""Recalculate Gate 1 results from the recovered workbook, without editing it."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = "Fair Baseline Score"
REPORTED = {"Human_grader": 8.11, "GPT-4_grader": 19.4,
            "GPT-4_grader/SKG": 2.79, "FAIR-GRADER": 1.88}
COLUMNS = ["Human_grader", BASE, *list(REPORTED)[1:]]


def read_scores(path):
    scores = pd.read_excel(path, sheet_name="Sheet1", index_col=0)
    if list(scores.columns) != COLUMNS or list(scores.index) != list(range(1, 141)):
        raise ValueError("Expected the original five score columns and project order 1–140")
    if not scores.apply(lambda col: col.between(0, 100)).all().all():
        raise ValueError("Missing or out-of-range score")
    return scores.rename_axis("project")


def audit(path, out):
    scores = read_scores(path)
    out.mkdir(parents=True, exist_ok=True)
    scores.describe().T.to_csv(out / "score_summary.csv")
    errors = scores[list(REPORTED)].sub(scores[BASE], axis=0)
    rows = []
    for method, reported in REPORTED.items():
        e = errors[method]
        sq = e ** 2
        rows.append(dict(method=method, reported=reported, n=len(e), sse=sq.sum(),
                         mse=sq.mean(), mae=e.abs().mean(), bias=e.mean(),
                         exact=e.eq(0).sum(), largest_error_project=e.abs().idxmax(),
                         mse_without_project_100=sq.drop(100).mean()))
    pd.DataFrame(rows).to_csv(out / "table3.csv", index=False)
    errors.apply(pd.Series.value_counts).fillna(0).astype(int).sort_index().to_csv(
        out / "signed_error_counts.csv", index_label="score_minus_reference")
    direct_sq = errors["GPT-4_grader"] ** 2
    ((direct_sq.sum() - direct_sq) / (len(scores)-1)).to_csv(
        out / "direct_leave_one_out.csv", header=["mse_after_omitting_project"])
    ax = scores.plot(figsize=(11, 5), linewidth=1.4,
                     color=["royalblue", "orangered", "gray", "goldenrod", "deepskyblue"])
    ax.set(xlabel="Project number", ylabel="Score", ylim=(0, 100), xlim=(1, 140))
    ax.grid(axis="y", alpha=.25)
    ax.legend(ncol=3, fontsize=8)
    ax.figure.tight_layout()
    ax.figure.savefig(out / "figure1.png", dpi=200)
    plt.close(ax.figure)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--out", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    audit(args.workbook, args.out)
