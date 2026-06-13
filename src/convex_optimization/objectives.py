"""Objective-function factories used in examples and tests."""

from collections.abc import Callable

import numpy as np

from .types import Array, Gradient, Hessian, Objective


def quadratic(Q: Array, q: Array, constant: float = 0.0) -> tuple[Objective, Gradient, Hessian]:
    """Return f(x)=0.5*x'Q*x+q'x+constant and its derivatives."""
    Q = np.asarray(Q, dtype=float)
    q = np.asarray(q, dtype=float)
    if Q.ndim != 2 or Q.shape[0] != Q.shape[1] or q.shape != (Q.shape[0],):
        raise ValueError("Q must be square and q must have a compatible shape")
    if not np.allclose(Q, Q.T):
        raise ValueError("Q must be symmetric")

    def objective(x: Array) -> float:
        return float(0.5 * x @ Q @ x + q @ x + constant)

    def gradient(x: Array) -> Array:
        return Q @ x + q

    def hessian(_: Array) -> Array:
        return Q.copy()

    return objective, gradient, hessian


def least_squares(A: Array, b: Array) -> tuple[Objective, Gradient]:
    """Return 0.5*||Ax-b||^2 and its gradient."""
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    if A.ndim != 2 or b.shape != (A.shape[0],):
        raise ValueError("A and b have incompatible shapes")

    def objective(x: Array) -> float:
        residual = A @ x - b
        return float(0.5 * residual @ residual)

    def gradient(x: Array) -> Array:
        return A.T @ (A @ x - b)

    return objective, gradient


def finite_difference_gradient(objective: Objective, epsilon: float = 1e-6) -> Gradient:
    """Construct a centered finite-difference gradient for diagnostics."""
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")

    def gradient(x: Array) -> Array:
        result = np.empty_like(x, dtype=float)
        for i in range(x.size):
            direction = np.zeros_like(x, dtype=float)
            direction[i] = epsilon
            result[i] = (objective(x + direction) - objective(x - direction)) / (2 * epsilon)
        return result

    return gradient

