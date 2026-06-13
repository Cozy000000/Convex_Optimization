"""Line-search routines separated from solvers for direct study."""

import numpy as np

from .types import Array, Gradient, Objective


def backtracking_armijo(
    objective: Objective,
    gradient: Gradient,
    x: Array,
    direction: Array,
    initial_step: float = 1.0,
    contraction: float = 0.5,
    sufficient_decrease: float = 1e-4,
    max_iterations: int = 60,
) -> float:
    """Find a step satisfying the Armijo sufficient-decrease condition."""
    if initial_step <= 0 or not 0 < contraction < 1 or not 0 < sufficient_decrease < 1:
        raise ValueError("invalid line-search parameters")
    directional_derivative = float(gradient(x) @ direction)
    if directional_derivative >= 0:
        raise ValueError("direction must be a descent direction")
    step = initial_step
    value = objective(x)
    for _ in range(max_iterations):
        if objective(x + step * direction) <= value + sufficient_decrease * step * directional_derivative:
            return step
        step *= contraction
    return step

