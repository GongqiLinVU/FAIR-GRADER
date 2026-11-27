"""Algorithm 1 on a fixed matrix of calibration-project criterion scores."""
from dataclasses import dataclass
import numpy as np
from .mcda import scores, weighted


@dataclass
class Fit:
    weights: np.ndarray
    losses: tuple
    stop: str


def project_simplex(v):
    v = np.asarray(v, dtype=float)
    u = np.sort(v)[::-1]
    thresholds = (np.cumsum(u) - 1) / np.arange(1, len(v) + 1)
    theta = thresholds[u > thresholds][-1]
    return np.maximum(v - theta, 0)


def fit(x, y, *, rate=.01, iterations=100, tolerance=1e-4, initial=None):
    x, y = scores(x), scores(y)
    w = np.full(7, 1/7) if initial is None else np.asarray(initial, dtype=float)
    weighted(x, w)
    if x.ndim != 2 or not len(x) or y.shape != (len(x),):
        raise ValueError("Expected one expert total per calibration project")
    if not np.isfinite(rate) or rate <= 0 or iterations < 1 or not np.isfinite(tolerance) or tolerance < 0:
        raise ValueError("Invalid optimisation parameters")
    losses = []
    for step in range(iterations + 1):
        residual = x @ w - y
        loss = float(np.mean(residual**2))
        losses.append(loss)
        if loss < tolerance:
            return Fit(w, tuple(losses), "mse_tolerance")
        if step == iterations:
            break
        gradient = 2 * (x.T @ residual) / len(y)
        w = project_simplex(w - rate * gradient)
    return Fit(w, tuple(losses), "iteration_limit")
