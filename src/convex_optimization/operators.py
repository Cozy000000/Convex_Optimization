"""Projection and proximal operators."""

import numpy as np

from .types import Array, Operator


def nonnegative_projection(x: Array) -> Array:
    return np.maximum(np.asarray(x, dtype=float), 0.0)


def box_projection(lower: Array | float, upper: Array | float) -> Operator:
    lower = np.asarray(lower, dtype=float)
    upper = np.asarray(upper, dtype=float)
    if np.any(lower > upper):
        raise ValueError("lower bounds must not exceed upper bounds")

    def project(x: Array) -> Array:
        return np.clip(x, lower, upper)

    return project


def l1_prox(threshold: float) -> Operator:
    """Return the proximal operator of threshold*||x||_1."""
    if threshold < 0:
        raise ValueError("threshold must be nonnegative")

    def prox(x: Array) -> Array:
        return np.sign(x) * np.maximum(np.abs(x) - threshold, 0.0)

    return prox

