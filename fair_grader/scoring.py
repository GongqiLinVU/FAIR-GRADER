"""Algorithm 2. Caller supplies the extractor, dynamic retriever and frozen scorer."""
from dataclasses import dataclass
import numpy as np
from .mcda import CRITERIA, TABLE_II, weighted


@dataclass(frozen=True)
class Evidence:
    source_id: str
    text: str
    project_id: str | None = None


@dataclass(frozen=True)
class Example:
    embedding: tuple
    evidence: Evidence


@dataclass(frozen=True)
class Assessment:
    score: float
    feedback: str


def unit_vector(values):
    v = np.asarray(values, dtype=float)
    norm = np.linalg.norm(v)
    if v.ndim != 1 or not v.size or not np.isfinite(norm) or norm == 0:
        raise ValueError("Expected a finite, nonzero embedding")
    return v / norm


def grade(project_id, submission, *, extract, static, retrieve, assess,
          held_out_ids, allowed_sources, weights=TABLE_II, threshold=.85):
    """extract -> (structured query text, embedding); retrieve -> Evidence iterable.

    assess receives submission, query, routed evidence and one rubric criterion.
    held_out_ids covers the whole evaluation split, allowed_sources a vetted snapshot.
    """
    if not -1 <= threshold <= 1:
        raise ValueError("Invalid cosine threshold")
    excluded = set(held_out_ids) | {project_id}

    def check(e):
        if not e.source_id or e.source_id not in allowed_sources or e.project_id in excluded:
            raise ValueError("Evidence outside approved evaluation corpus")

    query, embedding = extract(submission)
    vector = unit_vector(embedding)
    best, similarity = None, -np.inf
    for example in static:
        e = example.evidence
        check(e)
        if not e.project_id:
            raise ValueError("Historical examples require a project identifier")
        cosine = float(np.clip(vector @ unit_vector(example.embedding), -1, 1))
        if cosine > similarity:
            best, similarity = e, cosine
    if best is not None and similarity > threshold:
        route, evidence = "static", (best,)
    else:
        route, evidence = "dynamic", tuple(retrieve(query))
        if not evidence:
            raise ValueError("No dynamic evidence returned")
        for item in evidence:
            check(item)
    ratings = tuple(assess(submission, query, evidence, c) for c in CRITERIA)
    if any(not isinstance(r, Assessment) or not isinstance(r.feedback, str)
           or not r.feedback.strip() for r in ratings):
        raise ValueError("Expected criterion scores with feedback")
    total = weighted([r.score for r in ratings], weights)
    return dict(query=query, route=route, similarity=None if best is None else similarity,
                evidence=evidence, criteria=dict(zip(CRITERIA, ratings)), total=float(total))
