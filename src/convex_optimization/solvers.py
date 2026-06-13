"""Readable reference implementations of core first- and second-order methods."""

from collections.abc import Callable

import numpy as np

from .line_search import backtracking_armijo
from .types import (
    Array,
    Gradient,
    Hessian,
    IterationRecord,
    Objective,
    Operator,
    OptimizationResult,
    Status,
    StepSchedule,
)


def _result(
    x: Array, objective: Objective, status: Status, history: list[IterationRecord]
) -> OptimizationResult:
    return OptimizationResult(x.copy(), objective(x), status, len(history) - 1, tuple(history))


def _valid(x: Array, value: float) -> bool:
    return bool(np.all(np.isfinite(x)) and np.isfinite(value))


def gradient_descent(
    objective: Objective,
    gradient: Gradient,
    x0: Array,
    *,
    tolerance: float = 1e-8,
    max_iterations: int = 1000,
    step_size: float | None = None,
) -> OptimizationResult:
    """Gradient descent with a fixed step or Armijo backtracking."""
    x = np.asarray(x0, dtype=float).copy()
    history: list[IterationRecord] = []
    for iteration in range(max_iterations + 1):
        grad = gradient(x)
        residual = float(np.linalg.norm(grad))
        history.append(IterationRecord(iteration, objective(x), residual, 0.0))
        if residual <= tolerance:
            return _result(x, objective, Status.CONVERGED, history)
        if not _valid(x, history[-1].objective):
            return _result(x, objective, Status.NUMERICAL_ERROR, history)
        if iteration == max_iterations:
            break
        direction = -grad
        step = step_size or backtracking_armijo(objective, gradient, x, direction)
        x = x + step * direction
        history[-1] = IterationRecord(iteration, history[-1].objective, residual, step)
    return _result(x, objective, Status.MAX_ITERATIONS, history)


def newton_method(
    objective: Objective,
    gradient: Gradient,
    hessian: Hessian,
    x0: Array,
    *,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
) -> OptimizationResult:
    """Damped Newton method with Armijo backtracking."""
    x = np.asarray(x0, dtype=float).copy()
    history: list[IterationRecord] = []
    for iteration in range(max_iterations + 1):
        grad = gradient(x)
        residual = float(np.linalg.norm(grad))
        history.append(IterationRecord(iteration, objective(x), residual, 0.0))
        if residual <= tolerance:
            return _result(x, objective, Status.CONVERGED, history)
        if iteration == max_iterations:
            break
        try:
            direction = np.linalg.solve(hessian(x), -grad)
        except np.linalg.LinAlgError:
            return _result(x, objective, Status.NUMERICAL_ERROR, history)
        if float(grad @ direction) >= 0:
            return _result(x, objective, Status.NUMERICAL_ERROR, history)
        step = backtracking_armijo(objective, gradient, x, direction)
        x = x + step * direction
        history[-1] = IterationRecord(iteration, history[-1].objective, residual, step)
    return _result(x, objective, Status.MAX_ITERATIONS, history)


def projected_gradient(
    objective: Objective,
    gradient: Gradient,
    projection: Operator,
    x0: Array,
    *,
    step_size: float,
    tolerance: float = 1e-8,
    max_iterations: int = 1000,
    constraint_violation: Callable[[Array], float] = lambda _: 0.0,
) -> OptimizationResult:
    """Projected gradient using the gradient-mapping norm as residual."""
    if step_size <= 0:
        raise ValueError("step_size must be positive")
    x = projection(np.asarray(x0, dtype=float))
    history: list[IterationRecord] = []
    for iteration in range(max_iterations + 1):
        next_x = projection(x - step_size * gradient(x))
        residual = float(np.linalg.norm(x - next_x) / step_size)
        history.append(
            IterationRecord(iteration, objective(x), residual, step_size, constraint_violation(x))
        )
        if residual <= tolerance:
            return _result(x, objective, Status.CONVERGED, history)
        if iteration == max_iterations:
            break
        x = next_x
    return _result(x, objective, Status.MAX_ITERATIONS, history)


def subgradient_method(
    objective: Objective,
    subgradient: Gradient,
    x0: Array,
    *,
    step_schedule: StepSchedule,
    max_iterations: int = 1000,
    projection: Operator = lambda x: x,
) -> OptimizationResult:
    """Projected subgradient method returning the best iterate seen."""
    x = projection(np.asarray(x0, dtype=float))
    best_x = x.copy()
    best_value = objective(x)
    history: list[IterationRecord] = []
    for iteration in range(max_iterations):
        grad = subgradient(x)
        step = step_schedule(iteration)
        if step <= 0:
            raise ValueError("step schedule must be positive")
        value = objective(x)
        history.append(IterationRecord(iteration, value, float(np.linalg.norm(grad)), step))
        if value < best_value:
            best_x, best_value = x.copy(), value
        x = projection(x - step * grad)
    history.append(
        IterationRecord(max_iterations, objective(x), float(np.linalg.norm(subgradient(x))), 0.0)
    )
    if objective(x) < best_value:
        best_x = x.copy()
    return _result(best_x, objective, Status.MAX_ITERATIONS, history)


def proximal_gradient(
    smooth_objective: Objective,
    smooth_gradient: Gradient,
    nonsmooth_objective: Objective,
    prox: Operator,
    x0: Array,
    *,
    step_size: float,
    tolerance: float = 1e-8,
    max_iterations: int = 1000,
) -> OptimizationResult:
    """Proximal gradient; prox must already be scaled by step_size."""
    if step_size <= 0:
        raise ValueError("step_size must be positive")

    def objective(x: Array) -> float:
        return smooth_objective(x) + nonsmooth_objective(x)

    x = np.asarray(x0, dtype=float).copy()
    history: list[IterationRecord] = []
    for iteration in range(max_iterations + 1):
        next_x = prox(x - step_size * smooth_gradient(x))
        residual = float(np.linalg.norm(x - next_x) / step_size)
        history.append(IterationRecord(iteration, objective(x), residual, step_size))
        if residual <= tolerance:
            return _result(x, objective, Status.CONVERGED, history)
        if iteration == max_iterations:
            break
        x = next_x
    return _result(x, objective, Status.MAX_ITERATIONS, history)

