# FAIR-GRADER major revision plan

TE-2026-000259 · Target submission: 17 December 2026

Source: decision letter to authors, including both reviewer questionnaires. IDs below are author tracking labels. Q numbers refer to the journal's questionnaire. See the progress log for implemented changes. Record the evidence path or commit, revised page/lines, and response-letter paragraph before closing a row.

| ID and source | Requested change | Minimum work and acceptance check | Manuscript target |
|---|---|---|---|
| AE1 · AE | State evaluation goal and research questions | Frame project-level questions around grading agreement, error and time. Map each question to a comparison and outcome. | IV opening |
| AE2 · AE; R1 Q3 | Describe participants and projects | Identify course, semester, project types, sampling, submission materials and available demographics. Distinguish 140 teams from student headcount. Document unavailable fields and avoid substituting the 2026 cohort. | IV-A, Table I |
| AE3 · AE | Add appropriate inference | Prespecify project as pairing unit and primary comparison. Report paired difference in absolute error and project-bootstrap 95% CI with script and seed. Explain dependence and sampling limits. | IV-B |
| AE4 · AE; R2 Q5 | Compare findings with relevant studies | Build a compact comparison of assessment unit, rubric, reference grader, metric and feedback evidence. Cite verified archival studies and explain limits of numerical comparisons. | II, discussion |
| AE5 · AE | Discuss limitations | Cover consensus reference, team-level unit, model/version dependence, calibration provenance, representativeness and absent learning outcomes. | Discussion |
| R1a · flags, Q4 | Typing errors, length and accessibility | Tighten repeated claims; walk through one project in plain language; identify actual model and explain simplex weights. Verify notation and page count. | I, III, whole paper |
| R1b · Q2/Q4 | Dangling repository operation | Specify Algorithm 2 line 12 input, destination and timing or remove it. Clarify whether stored evaluations become available to later projects. | III-E, Algorithm 2 |
| R1c · Q2/Q4/Q5 | Motor-drive model, Eq. 55, Lyapunov and motor citations | Check submitted PDF against each locator; record what is present. Reply courteously with verified section/equation references for any mismatch. | Response letter |
| R1d · Q5 | Citation alignment, foundational literature and preprints | Audit cited claims including refs 5–8; add relevant foundational assessment research and check archival versions. Link findings to AE4. | II, references |
| R2a · reasons, Q1/Q2/Q4 | Explain how retrieved examples affect scores and how threshold is chosen | Trace one de-identified submission through extraction, similarity, threshold, branch, retrieved material, criterion justification and weighted total. Explain provenance of threshold. For a new comparison freeze model, prompt and weights; document static miss policy. Show static hit and dynamic fallback, labeling fixtures or new runs. | III-E; example or supplement |
| R2b · reasons, Q1/Q2 | Relate Table II weights to optimized weights | Trace fixed weights, uniform initialization, PGD update and final application. Distinguish historical settings that can be verified from reconstruction choices. Include a worked sum and document unavailable optimized weights. | III-D, Table II |
| R2c · Q1 | Explain leakage prevention | Map project IDs, KB snapshots, calibration labels, evaluation inputs and writebacks. Identify historical evidence and unknowns separately. For supplementary evaluation exclude held-out projects and their reference labels from retrieval and fitting. | III–IV, limitations |
| R2d · reasons, Q1/Q2 | Justify and explain kappa | Inspect recovered kappa workbook. Identify actual rater pairs, score categories, binning, weighting and denominator. Recompute where recoverable; otherwise qualify historical values and present a clearly labelled numerical agreement analysis. | IV-A/B, Table IV |
| R2e · reasons, Q1/Q2/Q4; R1 Q4 | Reconcile grading times and agreement | Make a source-to-claim ledger for times, units, rater pairs, agreement and percentage reductions. Resolve or qualify each occurrence in abstract, tables, results and conclusion. | Abstract, IV, VI |
| R2f · reasons, Q3 | Clarify control and experimental groups | Describe repeated assessment of the same projects by four graders and the separate expert reference. Explain why the design answers grader-performance questions and what a classroom intervention would require. | IV-A |
| R2g · reasons, Q3/Q6 | Support fairness and educational claims | Define expert alignment operationally; report signed errors where supported. Identify missing subgroup and student-learning outcomes. Limit conclusions and describe the teaching use case. | I, IV–VI |
| R2h · Q4/Q5 | Explain terms and novelty | Define RAG-GPT, hybrid KB scorer, kappa and Precision@5 at first use; specify what counts as a relevant retrieval. Use AE4 to distinguish the contribution from existing rubric graders. | II–IV |

## Implementation sequence

1. **Source audit.** Start with R2e and R2d. Preserve original vs recalculated vs supplementary values. The historical MSE discrepancy has no follow-up investigation in this revision plan.
2. **Method evidence.** Complete R1b and R2b/c before R2a so the worked example has a defined reference corpus, scoring rule and writeback policy. The 2B4 Implementation Report pilot can illustrate the evidence trail. Session records are optional student evidence; a dynamic KB retrieves reference material. Keep student records private.
3. **Evaluation and interpretation.** Complete AE1–3 and R2f/g. Use paired historical scores for inferential analysis. Run a supplementary comparison only for an identified open claim and state the dataset, model version and evaluation unit.
4. **Manuscript and response.** Complete AE4/5, R1a/c/d and R2h. Amend the manuscript after evidence review. Submit the journal-format manuscript in third person and a short point-by-point response. For each comment cite the action, supporting result and final page/lines. Check the course context, pedagogical problem, educator implications, evaluation evidence and applicable page charges.

## Progress log

| Items | Implementation | Evidence and remaining work |
|---|---|---|
| R2e · timing | Aligned abstract, introduction, results and conclusion with Table V in the Overleaf revision. | Mean time was 45 min for the human grader and 4 min for FAIR-GRADER, a reduction of 41 min (91.1%). Final response-letter page and line references are pending. |
| R2d and R2e · agreement | Revised Section IV and Table IV in the Overleaf revision to define exact-score and quadratic-weighted kappa against expert consensus. | The Numbers workbook shared columns match the complete score workbook on all 140 rows. Exact match counts are 81, 6, 111 and 132 for Human, direct GPT-4, GPT-4/SKG and FAIR-GRADER respectively. Unweighted kappa is 0.565, 0.018, 0.785 and 0.941. Quadratic-weighted kappa is 0.970, 0.923, 0.989 and 0.993. The historical direct GPT-4 value of 0.65 was not reproduced by the documented exact-score calculation. Final response-letter page and line references are pending. |
