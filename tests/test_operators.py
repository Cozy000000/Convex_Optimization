import numpy as np

from convex_optimization.operators import box_projection, l1_prox, nonnegative_projection


def test_projections():
    x = np.array([-2.0, 0.5, 3.0])
    np.testing.assert_allclose(nonnegative_projection(x), [0.0, 0.5, 3.0])
    np.testing.assert_allclose(box_projection(-1.0, 1.0)(x), [-1.0, 0.5, 1.0])


def test_l1_prox_is_soft_thresholding():
    np.testing.assert_allclose(l1_prox(1.0)(np.array([-2.0, -0.5, 3.0])), [-1.0, 0.0, 2.0])

