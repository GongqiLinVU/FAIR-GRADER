# Section III reconstruction

Use fair_grader.mcda.weighted for fixed weights and fair_grader.pgd.fit for expert-supervised calibration. The seven ordered criteria follow Table II. Algorithm 1 initializes uniformly. The CLI compares the two choices on the same held-out projects. Historical optimized weights and their relationship to Table II remain unknown.

## Algorithm choices

* Equations (4) and (5) give a weighted sum and mean squared error. Algorithm 1 accumulates a gradient of the sum. We use the derivative of the stated mean, 2 Xᵀ(Xw−y)/n, and Euclidean projection onto the probability simplex after every update. The default step is 0.01, maximum 100 updates, absolute training MSE tolerance 0.0001. The fit exposes the entire loss history and termination reason.
* Criterion scores are held fixed across optimization steps. This makes the stated gradient valid and avoids re-generating assessments each iteration. Whether the original implementation cached these values is unknown.
* The illustrative five-criterion arithmetic on page 6 gives 84.50 using the printed inputs. The text prints 84.35. The actual rubric has seven criteria.
* Algorithm 2 selects the best static cosine match strictly above 0.85 (configurable), otherwise invokes dynamic retrieval. A tie uses the first exemplar in supplied corpus order. Extraction, query expansion/retrieval and frozen-model scoring are injectable functions. A returned assessment contains seven scores and feedback items, the weighted total, retrieval query, route, best similarity and source evidence. Static historical rubric evaluations can be provided as evidence text. The dynamic provider should expand the structured query and return sourced rubric passages or project examples. External providers, original prompts and historical KBs have not been recovered.
* Supply a vetted source allowlist and all held-out project IDs. Both routes reject explicitly excluded projects. The caller must verify corpus provenance, including that unlabelled passages do not copy submissions or reference scores. Do not append evaluation results to the retrieval corpus.

## What can run now

The recovered workbook supplies final totals only. Gate 1's paired score audit runs directly on those totals. It cannot identify seven subscores per project, calibration membership or the weights that generated the historical scores.

Six offline tests exercise MCDA, projection, fitting, split protection and both routes. All fixture values are synthetic. In a seven-row known-solution test, the paper settings reduce MSE from 0.510204 to 0.00008099 in 13 updates. With a different valid score matrix (100 times the identity), the same settings raise MSE from 17.34694 to 507.14286 after 100 updates. This establishes a numerical limitation of the fixed learning rate. It does not establish what happened in the original experiment. Preserve the default for comparison. Assess convergence on calibration data before interpreting a fitted model.

## Minimum inputs for the next empirical run

Supply two private CSVs, one calibration set and one independently held-out evaluation set. Each needs project_id, the seven exact criterion column names listed in fair_grader/mcda.py, and expert_total, on the 0–100 scale. Each criterion score should have an identifiable source and scoring configuration. Preserve original split assignments when available and label any new split separately. The runner rejects overlapping project IDs and reports both held-out MSEs, fitted weights, updates and stop reason. Duplicate content under different identifiers requires a provenance check. If only one project can be recovered initially, its seven subscores suffice to trace a Table II score; they cannot validate fitted weights.

To reconstruct grading from submissions, also recover a de-identified submission, the matching rubric descriptions, a vetted static snapshot with historical evaluations and comparable embeddings, a dynamic evidence source, and the extraction/scoring prompt and model configuration. If historical components are unavailable, label any replacement run as supplementary. Keep raw inputs and individual results outside this public repository.
