# FAIR-GRADER revision review

TE-2026-000259 · Target submission 17 December 2026

## Manuscript length

The original submission PDF is **11 pages**. The current red-marked Overleaf build is **10 pages** after the R2c revision. Use 11 pages as the working baseline. A draft of up to 12 pages is acceptable during revision. Check the compiled total after each round. If a change would take the draft beyond 12 pages, trim nearby repetition or consolidate tables before adding further material.

Aim for 11 pages or fewer at final review. If the paper is in the Scholarship of Application or Discovery category, aim for 10 pages to stay within the decision letter's no-charge allowance, subject to retaining the explanations and evidence requested by the reviewers. The letter gives Scholarship of Integration a 12-page no-charge allowance. These thresholds refer to published journal pages. Confirm the submission category and any applicable charges before final submission.

## Changes awaiting author acceptance

Open the PDF preview in the [Overleaf revision](https://www.overleaf.com/project/6b09619e51145766feb03ac7). Red text marks the revised wording and Table IV. Use the section names below to find each change. Acceptance returns the marked text to its normal color.

Reviewer 2 requested reconciliation of grading times and agreement results across the manuscript (R2e) and an explanation of how Cohen’s kappa was calculated for numerical scores (R2d). Reviewer 1’s questionnaire also flagged conflicting grading times.

| Reviewer item | Where to look | Before | After | Why it addresses the comment |
|---|---|---|---|---|
| R2e · timing | Abstract and Introduction, contributions | Claimed about 90% less time. The abstract also claimed a 22-point consistency gain. | Abstract gives 45 to 4 minutes per project (about 91%). Introduction uses the same reduction. The abstract's 22-point claim was removed. | Ties the summary to Table V and removes an agreement claim whose starting value differed from Table IV. |
| R2e · timing | IV-B, Scalability and Table V | Used “91% faster,” while the conclusion cited 10 to 1 minutes. | Reports 1 minute for GPT-4, 2 with static retrieval, and 4 for FAIR-GRADER. Compared with 45 minutes for human grading, FAIR-GRADER used 41 fewer minutes per project (about 91% less time). | States the unit and denominator. The Table V entries support the revised text. |
| R2d · method | IV-A, Performance Metrics, Score agreement | Gave the kappa formula and qualitative bands without specifying how numerical totals became categories. | Specifies 140 project pairs per grader against expert consensus. Each integer total is its own category. Defines exact agreement, expected agreement and quadratic weighting. | Readers can reproduce the comparison and see how the weighted measure accounts for the size of a score difference. |
| R2d and R2e · results | IV-B, Agreement with the Expert Reference and Table IV | Reported 0.57, 0.65, 0.79 and 0.94, with a conflicting description of the comparison as agreement among graders. | Adds exact-match percentages and both kappa columns. Direct GPT-4’s historical 0.65 is disclosed as unreproduced and the recalculated unweighted value is 0.018. | Names the common reference and identifies which result changed and why. |
| R2e · agreement | IV-C, Experimental Conclusion | Claimed the highest consistency. | States the highest observed agreement under both kappa calculations. | Specifies the metric and confines the comparison to observed results. |
| R2e · timing and agreement | VI, Conclusion, opening results summary | Gave 10 to 1 minutes and a kappa change from 0.72 to 0.94. | Gives 45 to 4 minutes and weighted kappa of 0.970 for the human grader and 0.993 for FAIR-GRADER. The surrounding results summary also uses more restrained wording about expert alignment and feedback coverage. | Uses the same values as Tables IV and V and identifies the type of kappa. |

| R1b · scoring pseudocode | III-E, Algorithm 2 and closing paragraph | Included an undefined “Repository (marked project)” operation and returned only the total in the pseudocode. | The function returns criterion scores, the weighted total and feedback. The proposed held-out procedure keeps the retrieval corpus fixed, with separate archiving after scoring. | Clarifies what step produces the result and where archiving belongs. Historical writeback behavior remains to be verified under R2c. |
| R2b · weight optimization | III-D, Algorithm 1 | Described five phases and accumulated a gradient without dividing by the number of projects used for MSE. | Shows fixed criterion scores, uniform initialization, MSE and its normalized gradient, simplex projection and the fitted weight vector. Evaluation projects use these weights without their reference totals. | Makes the calibration update and its relationship to scoring explicit. |
| R2b · baseline weights | III-E numerical example and IV-A, text around Table II | Illustrated five weights with an incorrect sum. The relation between Table II and optimized weights was implicit. | Shows a seven-criterion fixed-weight example totaling 83.30. Describes Table II as the predefined vector and records that the original fitted vector and calibration membership could not be recovered from the archived totals. | Distinguishes the printed rubric, the proposed calibration procedure and the limits of the historical record. |

| R2c · data leakage | IV-A, Data separation for held-out evaluation | The manuscript did not specify how held-out projects and reference scores were excluded from calibration and both retrieval branches. | The reconstructed protocol defines disjoint project sets, a fixed retrieval corpus, checks for overlap and near duplicates, and access to evaluation reference scores only after predictions are fixed. | Documents where leakage could occur and the controls for a future held-out run. |
| R2c · historical evidence and writeback | IV-C, V-B and VI | Historical comparisons were stated without a qualification about split and corpus provenance. The discussion described annotations flowing back into retrieval. | Historical comparisons are described as descriptive because corpus snapshots, split membership and writeback logs are unavailable in the recovered materials. Reviewed annotations can inform later versions of the corpus. | Distinguishes the recoverable historical evidence from the reconstructed evaluation protocol. Existing offline tests passed, including split and retrieval checks. Those tests use synthetic fixtures. |

**Status** · R2d, R2e, R1b, R2b and R2c manuscript edits are awaiting author acceptance. The current red-marked draft is 10 pages. Final page and line numbers will be added to the point-by-point response after pagination is stable.

## Full work plan

TE-2026-000259 · Target submission: 17 December 2026

Source: decision letter to authors, including both reviewer questionnaires. IDs below are author tracking labels. Q numbers refer to the journal's questionnaire. The review table above records edits ready for author review. Record the evidence path or commit, revised page/lines, and response-letter paragraph before closing a row.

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

