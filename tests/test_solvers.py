import numpy as np

from convex_optimization import (
    Status,
    gradient_descent,
    l1_prox,
    newton_method,
    nonnegative_projection,
    projected_gradient,
    proximal_gradient,
    quadratic,
)


def test_gradient_and_newton_solve_positive_definite_quadratic():
    Q = np.diag([1.0, 10.0])
    q = np.array([-2.0, 5.0])
    objective, gradient, hessian = quadratic(Q, q)
    expected = -np.linalg.solve(Q, q)
    gd = gradient_descent(objective, gradient, np.zeros(2))
    newton = newton_method(objective, gradient, hessian, np.zeros(2))
    assert gd.status == Status.CONVERGED
    assert newton.status == Status.CONVERGED
    np.testing.assert_allclose(gd.x, expected, atol=1e-6)
    np.testing.assert_allclose(newton.x, expected, atol=1e-10)
    assert all(a.objective >= b.objective for a, b in zip(gd.history, gd.history[1:]))


def test_projected_gradient_satisfies_nonnegative_solution():
    objective, gradient, _ = quadratic(np.eye(2), np.array([1.0, -2.0]))
    result = projected_gradient(
        objective, gradient, nonnegative_projection, np.array([-4.0, 8.0]), step_size=1.0
    )
    assert result.status == Status.CONVERGED
    np.testing.assert_allclose(result.x, [0.0, 2.0])


def test_proximal_gradient_solves_separable_lasso():
    target = np.array([3.0, 0.5, -2.0])

    def smooth(x):
        return float(0.5 * np.sum((x - target) ** 2))

    def gradient(x):
        return x - target

    regularization = 1.0
    result = proximal_gradient(
        smooth,
        gradient,
        lambda x: regularization * float(np.linalg.norm(x, 1)),
        l1_prox(regularization),
        np.zeros(3),
        step_size=1.0,
    )
    assert result.status == Status.CONVERGED
    np.testing.assert_allclose(result.x, [2.0, 0.0, -1.0])

