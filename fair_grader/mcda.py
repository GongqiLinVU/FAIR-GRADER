"""Section III, equations (1) and (4)."""
import numpy as np

CRITERIA = ("Background Clarity", "Requirement Coverage", "Design and Architecture",
            "Implementation Quality", "Testing and Validation", "Project Management",
            "Presentation and Communication")
TABLE_II = (.15, .15, .20, .20, .10, .10, .10)


def scores(values):
    a = np.asarray(values, dtype=float)
    if not np.isfinite(a).all() or np.any((a < 0) | (a > 100)):
        raise ValueError("Scores must be finite values from 0 to 100")
    return a


def weighted(values, weights=TABLE_II):
    a, w = scores(values), np.asarray(weights, dtype=float)
    if a.ndim not in (1, 2) or a.shape[-1] != len(CRITERIA):
        raise ValueError("Expected seven criterion scores in Table II order")
    if w.shape != (7,) or np.any(w < 0) or not np.isclose(w.sum(), 1, rtol=0, atol=1e-10):
        raise ValueError("Expected seven nonnegative weights summing to one")
    return a @ w
