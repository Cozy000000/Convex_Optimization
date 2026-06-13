"""Residuals that connect numerical output to optimality theory."""

import numpy as np

from .types import Array, Gradient, Operator


def gradient_mapping(gradient: Gradient, projection: Operator, x: Array, step: float) -> Array:
    """Return (x - projection(x-step*grad(x)))/step."""
    if step <= 0:
        raise ValueError("step must be positive")
    return (x - projection(x - step * gradient(x))) / step


def equality_kkt_residual(
    gradient: Gradient, x: Array, A: Array, b: Array, multiplier: Array
) -> float:
    """Euclidean norm of stationarity and equality-feasibility residuals."""
    stationarity = gradient(x) + A.T @ multiplier
    feasibility = A @ x - b
    return float(np.linalg.norm(np.concatenate([stationarity, feasibility])))

