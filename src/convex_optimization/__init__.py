"""Small, readable implementations for studying optimization algorithms."""

from .objectives import least_squares, quadratic
from .operators import box_projection, l1_prox, nonnegative_projection
from .solvers import (
    gradient_descent,
    newton_method,
    projected_gradient,
    proximal_gradient,
    subgradient_method,
)
from .types import IterationRecord, OptimizationResult, Status

__all__ = [
    "IterationRecord",
    "OptimizationResult",
    "Status",
    "box_projection",
    "gradient_descent",
    "l1_prox",
    "least_squares",
    "newton_method",
    "nonnegative_projection",
    "projected_gradient",
    "proximal_gradient",
    "quadratic",
    "subgradient_method",
]

