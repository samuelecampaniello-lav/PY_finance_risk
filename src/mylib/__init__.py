"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions / classes.
Remember to always add here the new ones.
"""

from .SC_data    import DataFiles, delete_data
from .SC_fin_par import TrjPar, GaussPar, Returns
from .SC_finance import Portfolio, RiskMeasures
from .SC_global  import S_0, DAYS_PER_YEAR, T_STUDENT_DOF, SEED, ROOT, INPUT_DATA, OUTPUT_DATA, TEMP_DATA, GENERATORS
from .SC_graph   import save_plot, DrawGraph, hist_plot, scatter_plot, line_plot, linear_fit_label
from .SC_gui     import InteractiveTrj
from .SC_math    import TimeSeries, linear_fit
from .SC_mat_par import LinearFit
from .SC_random  import gauss_steps, fat_tailed_steps, MarketGeneration

__all__ = [
    "DataFiles",
    "delete_data",

    "TrjPar", 
    "GaussPar",
    "Returns",

    "Portfolio",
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
    "DrawGraph",
    "hist_plot",
    "scatter_plot",
    "line_plot",
    "LinearFit",
    "linear_fit_label",

    "InteractiveTrj",

    "TimeSeries",
    "linear_fit",

    "LinearFit",

    "gauss_steps",
    "fat_tailed_steps",
    "MarketGeneration"
]
