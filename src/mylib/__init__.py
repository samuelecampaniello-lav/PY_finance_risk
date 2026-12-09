"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions / classes.
Remember to always add here the new ones.
"""

from .SC_classes import TrjPar, RetPar, Asset
from .SC_data    import DataFiles, delete_data
from .SC_finance import returns, log_returns, RiskMeasures
from .SC_global  import S_0, DAYS_PER_YEAR, T_STUDENT_DOF, SEED, ROOT, INPUT_DATA, OUTPUT_DATA, TEMP_DATA
from .SC_graphs  import save_plot, hist_plot, scatter_plot, line_plot, linear_fit_label
from .SC_gui     import InteractiveTrj
from .SC_math    import means, stdevs, cov_matrix, qtiles, linear_fit
from .SC_random  import gauss_steps, fat_tailed_steps, abm, gbm, fat_tailed_gbm

__all__ = [
    "TrjPar",
    "RetPar",
    "Asset",

    "DataFiles",
    "delete_data",

    "returns",
    "log_returns",
    "RiskMeasures",

    "S_0",
    "DAYS_PER_YEAR",
    "T_STUDENT_DOF",
    "SEED",
    "ROOT",
    "INPUT_DATA",
    "OUTPUT_DATA",
    "TEMP_DATA",

    "save_plot",
    "hist_plot",
    "scatter_plot",
    "line_plot",
    "linear_fit_label",

    "InteractiveTrj",

    "means",
    "stdevs",
    "cov_matrix",
    "qtiles",
    "linear_fit",

    "gauss_steps",
    "fat_tailed_steps",
    "abm",
    "gbm",
    "fat_tailed_gbm"
]
