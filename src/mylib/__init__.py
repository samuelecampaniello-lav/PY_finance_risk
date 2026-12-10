"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions / classes.
Remember to always add here the new ones.
"""

from .SC_classes import TrjPar, GaussPar, Returns, Portfolio
from .SC_data    import DataFiles, delete_data
from .SC_finance import RiskMeasures
from .SC_global  import S_0, DAYS_PER_YEAR, T_STUDENT_DOF, SEED, ROOT, INPUT_DATA, OUTPUT_DATA, TEMP_DATA, GENERATORS
from .SC_graphs  import save_plot, hist_plot, scatter_plot, line_plot, linear_fit_label
from .SC_gui     import InteractiveTrj
from .SC_math    import TimeSeries, linear_fit
from .SC_random  import gauss_steps, fat_tailed_steps, MarketGeneration

__all__ = [
    "TrjPar",
    "GaussPar",
    "Returns",
    "Portfolio",

    "DataFiles",
    "delete_data",

    "RiskMeasures",

    "S_0",
    "DAYS_PER_YEAR",
    "T_STUDENT_DOF",
    "SEED",
    "ROOT",
    "INPUT_DATA",
    "OUTPUT_DATA",
    "TEMP_DATA",
    "GENERATORS",

    "save_plot",
    "hist_plot",
    "scatter_plot",
    "line_plot",
    "linear_fit_label",

    "InteractiveTrj",

    "TimeSeries",
    "linear_fit",

    "gauss_steps",
    "fat_tailed_steps",
    "MarketGeneration"
]
