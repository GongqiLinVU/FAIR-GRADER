# FAIR-GRADER

This repository contains the reproducibility code for FAIR-GRADER. The Gate 1 audit compares four sets of project scores with a paired expert reference and regenerates Figure 1 and Table III.

## Run the audit

Use Python 3.11 or newer and a locally held copy of the recovered score workbook.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python experiments/audit.py "/path/to/final_score_result.xlsx"
python tests/verify.py "/path/to/final_score_result.xlsx" outputs/table3.csv
```

The audit writes the figure, metric tables and project-level diagnostics under `outputs/`. Keep confidential assessment data, project-level outputs, student submissions and unpublished manuscript files outside version control.

## Reconstructed algorithms

The offline implementation covers Section III and Algorithms 1–2. See [implementation notes](docs/reconstruction.md) for assumptions, required inputs and test results.

~~~sh
python -m unittest discover -s tests -v
python -m experiments.fit_weights calibration.csv evaluation.csv
~~~
