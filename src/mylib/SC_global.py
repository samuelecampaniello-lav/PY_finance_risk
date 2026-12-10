"""
GLOBAL PARAMETERS

Some variables used throughout my codes
"""

from pathlib import Path
from typing import NamedTuple
import numpy as np

# Reoccurring parameters
S_0= 100
DAYS_PER_YEAR = 252
T_STUDENT_DOF = 5
SEED = 273

# Lists
GENERATORS = {"abm", "gbm", "fat_tailed_gbm"}

# Useful paths to directories
ROOT = Path(__file__).resolve().parents[2]
INPUT_DATA = ROOT / "data" / "input"
OUTPUT_DATA = ROOT / "data" / "output"
TEMP_DATA = ROOT / "data" / "temp"

# Types (to be moved)
class LinearFit(NamedTuple):
    slope: np.ndarray
    intercept: np.ndarray
    slope_err: np.ndarray       # standard error of the slope
    intercept_err: np.ndarray   # standard error of the intercept
    r2: np.ndarray
    p_value: np.ndarray         # test of slope = 0
    n: int                      # number of points
