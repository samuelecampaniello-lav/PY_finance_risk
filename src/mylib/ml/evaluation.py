"""
EVALUATION OF MACHINE LEARNING MODELS

In finance the data are ordered in time: never shuffle them, 
never train on the future to predict the past.
"""
import numpy as np


# Splits X, y in train (the past) and test (the future), leaving a gap in between
# The gap must be at least the horizon of the target: otherwise the last training 
# targets would overlap with the first test days (leakage)
def time_split(X:np.ndarray, y:np.ndarray, test_fraction:float = 0.25, gap:int = 0
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:

    # Check geometry and fraction
    if len(X) != len(y):
        raise ValueError("X and y must have the same number of rows")
    if not 0 < test_fraction < 1:
        raise ValueError("test_fraction must be between 0 and 1")

    # First row of the test set; the training set stops `gap` rows before
    n_test_start = int(len(X) * (1 - test_fraction))
    n_train_end  = n_test_start - gap
    if n_train_end < 1:
        raise ValueError("Not enough data for this gap and test_fraction")

    return X[:n_train_end], X[n_test_start:], y[:n_train_end], y[n_test_start:]


# Root mean square error
def rmse(y_true:np.ndarray, y_pred:np.ndarray) -> float:
    return float(np.sqrt(np.mean((np.asarray(y_true) - np.asarray(y_pred))**2)))
