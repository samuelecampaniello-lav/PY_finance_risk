"""
MATHEMATICAL PARAMETERS

Classes containing various types of mathematical aggregations
"""
import numpy as np
from typing import NamedTuple

# Type (to be moved)
class LinearFit(NamedTuple):
    slope: np.ndarray
    intercept: np.ndarray
    slope_err: np.ndarray       # standard error of the slope
    intercept_err: np.ndarray   # standard error of the intercept
    r2: np.ndarray
    p_value: np.ndarray         # test of slope = 0
    n: int                      # number of points


