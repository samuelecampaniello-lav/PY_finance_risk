"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions: from mylib import <function_name>
Remember to always add here the new functions.
"""

import numpy as np
from .SC_analysis import factorial
from .SC_random import gauss_steps, abm, gbm

__all__ = [
    "factorial",
    "gauss_steps"
    "abm"
    "gbm"
]
