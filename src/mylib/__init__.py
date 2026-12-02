"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions: from mylib import <function_name>
Remember to always add here the new functions.
"""

from .SC_graphs import traj_plot, hist_plot
from .SC_math import means, stdevs, qtiles
from .SC_random import gauss_steps, abm, gbm
from .SC_finance import returns, log_returns, historic_VaR, historic_ES

__all__ = [
    "traj_plot",
    "hist_plot",
    "means",
    "stdevs",
    "qtiles"
    "gauss_steps",
    "abm",
    "gbm",
    "returns",
    "log_returns",
    "historic_VaR"
    "historic_ES"
]
