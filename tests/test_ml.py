""" TESTS FOR MACHINE LEARNING """

import numpy               as     np
from   mylib.ml.features   import vol_dataset
from   mylib.ml.evaluation import time_split


# USEFUL -------------------------

# 300 returns of a fixed random seed
def fake_returns() -> np.ndarray:
    return np.random.default_rng(1).normal(0, 0.01, 300)


# FEATURES -------------------------

def test_dataset_geometry():

    # X and y must have the same rows, and no NaN
    X, y = vol_dataset(fake_returns(), horizon=5)
    assert len(X) == len(y)
    assert np.isfinite(X).all() and np.isfinite(y).all()

def test_features_do_not_see_the_future():

    # Changing the last returns must not change the features of earlier rows
    r = fake_returns()
    X1, _ = vol_dataset(r, horizon=5)
    r2 = r.copy()
    r2[-3:] = 1.0
    X2, _ = vol_dataset(r2, horizon=5)
    assert np.array_equal(X1[:-10], X2[:-10])


# EVALUATION -------------------------

def test_time_split_order_and_gap():

    # Train rows come before test rows, with `gap` rows discarded in between
    X = np.arange(100).reshape(-1, 1)
    y = np.arange(100)
    X_tr, X_te, y_tr, y_te = time_split(X, y, test_fraction=0.2, gap=5)
    assert y_tr.max() + 5 < y_te.min()
