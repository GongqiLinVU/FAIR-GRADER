"""All inputs here are synthetic fixtures for implementation checks only."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock
import numpy as np
import pandas as pd
from fair_grader.mcda import CRITERIA, TABLE_II, weighted
from fair_grader.pgd import fit, project_simplex
from fair_grader.scoring import Assessment, Evidence, Example, grade
from experiments.fit_weights import compare


class ReconstructionTests(unittest.TestCase):
    def test_weighted(self):
        self.assertAlmostEqual(weighted([100, 80, 60, 40, 20, 0, 100]), 59)
        for values, weights in [([101]*7, TABLE_II), ([80]*6, TABLE_II), ([80]*7, [1]*7)]:
            with self.assertRaises(ValueError):
                weighted(values, weights)

    def test_projection(self):
        np.testing.assert_allclose(project_simplex([-.4, .4, 1.0]), [0, .2, .8])

    def test_known_weights(self):
        x = 10*np.eye(7)
        target = np.arange(1, 8)/28
        result = fit(x, x @ target)
        self.assertEqual(result.stop, "mse_tolerance")
        np.testing.assert_allclose(result.weights, target, atol=.003)

    def test_paper_step_can_cycle(self):
        x = 100*np.eye(7)
        result = fit(x, x @ np.array(TABLE_II))
        self.assertEqual(result.stop, "iteration_limit")
        self.assertGreater(result.losses[-1], result.losses[0])

    def test_disjoint_evaluation(self):
        with tempfile.TemporaryDirectory() as folder:
            paths = [Path(folder)/name for name in ("train.csv", "test.csv")]
            for i, path in enumerate(paths):
                x = 10*np.eye(7) + i
                df = pd.DataFrame(x, columns=CRITERIA)
                df["project_id"] = [f"{i}-{j}" for j in range(7)]
                df["expert_total"] = weighted(x)
                df.to_csv(path, index=False)
            result = compare(*paths)
            self.assertLess(result["evaluation_mse"]["pgd"], .0001)
            self.assertAlmostEqual(result["evaluation_mse"]["table_ii"], 0)
            with self.assertRaisesRegex(ValueError, "overlap"):
                compare(paths[0], paths[0])

    def test_routes_and_evidence(self):
        old = Evidence("archive", "Synthetic rubric example", "train-1")
        guide = Evidence("rubric", "Synthetic domain guide")
        retrieve = Mock(return_value=[guide])
        assess = Mock(return_value=Assessment(70, "Synthetic feedback"))
        options = dict(extract=lambda s: ("query", [1, 0]), retrieve=retrieve, assess=assess,
                       held_out_ids={"test-2"}, allowed_sources={"archive", "rubric"})
        def run(vector, evidence=old, **extra):
            return grade("test-1", "synthetic submission", static=[Example(vector, evidence)],
                         **options, **extra)
        self.assertEqual(run((1, 0))["route"], "static")
        retrieve.assert_not_called()
        self.assertEqual(assess.call_count, 7)
        dynamic = run((1, 0), threshold=1)
        self.assertEqual(dynamic["evidence"], (guide,))
        self.assertAlmostEqual(dynamic["total"], 70)
        retrieve.assert_called_once_with("query")
        with self.assertRaises(ValueError):
            run((1, 0), Evidence("archive", "excluded example", "test-2"))
        retrieve.return_value = [Evidence("unknown", "unapproved")]
        with self.assertRaises(ValueError):
            run((0, 1))
