"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions: from mylib import <function_name>
Remember to always add here the new functions.
"""

from .SC_classes import TrjPar, RetPar, Asset
from .SC_data    import write_CSV, read_CSV, delete_data
from .SC_finance import returns, log_returns, max_drawdown, historic_VaR, historic_ES, parametric_VaR, parametric_ES
from .SC_global  import S_0, DAYS_PER_YEAR, T_STUDENT_DOF, SEED, ROOT, INPUT_DATA, OUTPUT_DATA, TEMP_DATA
from .SC_graphs  import save_plot, trj_plot, hist_plot, scatter_plot, line_plot, linear_fit_label
from .SC_gui     import InteractiveTrj
from .SC_math    import means, stdevs,cov_matrix, qtiles, linear_fit
from .SC_mixin   import SaveModule
from .SC_random  import gauss_steps, fat_tailed_steps, abm, gbm, fat_tailed_gbm

__all__ = [
    "TrjPar",
    "RetPar",
    "Asset",
    "write_CSV",
    "read_CSV",
    "delete_data",
    "returns",
    "log_returns",
    "max_drawdown",
    "historic_VaR",
    "historic_ES",
    "parametric_VaR",
    "parametric_ES",
    "S_0",
    "DAYS_PER_YEAR",
    "T_STUDENT_DOF",
    "SEED",
    "ROOT",
    "INPUT_DATA",
    "OUTPUT_DATA",
    "TEMP_DATA",
    "save_plot",
    "trj_plot",
    "hist_plot",
    "scatter_plot",
    "line_plot",
    "means",
    "stdevs",
    "cov_matrix",
    "qtiles",
    "linear_fit",
    "SaveModule",
    "linear_fit_label",
    "InteractiveTrj",
    "gauss_steps",
    "fat_tailed_steps",
    "abm",
    "gbm",
    "fat_tailed_gbm"
]
