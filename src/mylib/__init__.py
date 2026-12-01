"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions: from mylib import <function_name>
Remember to always add here the new functions.
"""

from .SC_analysis import factorial
from .SC_random import gauss_steps, abm, gbm
from .SC_graphs import traj_plot

__all__ = [
    "factorial",
    "gauss_steps"
    "abm"
    "gbm"
    "traj_plot"
]
