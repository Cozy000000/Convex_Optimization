"""Shared interfaces used by every solver."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Callable

import numpy as np
from numpy.typing import NDArray

Array = NDArray[np.float64]
Objective = Callable[[Array], float]
Gradient = Callable[[Array], Array]
Hessian = Callable[[Array], Array]
Operator = Callable[[Array], Array]
StepSchedule = Callable[[int], float]


class Status(str, Enum):
    CONVERGED = "converged"
    MAX_ITERATIONS = "max_iterations"
    NUMERICAL_ERROR = "numerical_error"


@dataclass(frozen=True)
class IterationRecord:
    iteration: int
    objective: float
    residual_norm: float
    step_size: float
    constraint_violation: float = 0.0


@dataclass(frozen=True)
class OptimizationResult:
    x: Array
    objective: float
    status: Status
    iterations: int
    history: tuple[IterationRecord, ...] = field(default_factory=tuple)

