import numpy as np
import pytest

from convex_optimization.objectives import finite_difference_gradient, least_squares, quadratic


def test_quadratic_derivatives_match_finite_difference():
    Q = np.array([[4.0, 1.0], [1.0, 2.0]])
    q = np.array([-1.0, 3.0])
    objective, gradient, hessian = quadratic(Q, q)
    x = np.array([0.4, -0.7])
    np.testing.assert_allclose(gradient(x), finite_difference_gradient(objective)(x), atol=1e-6)
    np.testing.assert_allclose(hessian(x), Q)


def test_least_squares_gradient():
    A = np.array([[1.0, 2.0], [3.0, -1.0], [0.0, 1.0]])
    b = np.array([1.0, 2.0, -1.0])
    objective, gradient = least_squares(A, b)
    x = np.array([0.2, -0.3])
    np.testing.assert_allclose(gradient(x), finite_difference_gradient(objective)(x), atol=1e-6)


def test_quadratic_rejects_nonsymmetric_matrix():
    with pytest.raises(ValueError):
        quadratic(np.array([[1.0, 2.0], [0.0, 1.0]]), np.zeros(2))

