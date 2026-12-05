"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions: from mylib import <function_name>
Remember to always add here the new functions.
"""

from .SC_data    import write_CSV, read_CSV, delete_data
from .SC_finance import returns, log_returns, historic_VaR, historic_ES, parametric_VaR, parametric_ES
from .SC_global  import DAYS_PER_YEAR, T_STUDENT_DOF, ROOT, INPUT_DATA, OUTPUT_DATA, TEMP_DATA
from .SC_graphs  import traj_plot, hist_plot
from .SC_math    import means, stdevs,cov_matrix, qtiles
from .SC_random  import gauss_steps, fat_tailed_steps, abm, gbm, fat_tailed_gbm

__all__ = [
    "write_CSV",
    "read_CSV",
    "delete_data",
    "returns",
    "log_returns",
    "historic_VaR",
    "historic_ES",
    "parametric_VaR",
    "parametric_ES",
    "DAYS_PER_YEAR",
    "T_STUDENT_DOF",
    "ROOT",
    "INPUT_DATA",
    "OUTPUT_DATA",
    "TEMP_DATA",
    "traj_plot",
    "hist_plot",
    "means",
    "stdevs",
    "cov_matrix",
    "qtiles",
    "gauss_steps",
    "fat_tailed_steps",
    "abm",
    "gbm",
    "fat_tailed_gbm"
]
