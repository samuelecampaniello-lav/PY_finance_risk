"""
MYLIB: PERSONAL LIBRARY

Only public API here: inside the package, always import from the precise module, 
never from here.

Layers (each one imports only from the ones above it in this list):
config  ->  params  ->  tools/  ->  mixins/  ->  portfolio  ->  apps/
"""

from mylib.config    import S_0, DAYS_PER_YEAR, T_STUDENT_DOF, SEED, ROOT, INPUT_DATA, OUTPUT_DATA, TEMP_DATA, GENERATORS
from mylib.params    import TrjPar, GaussPar, LinearFit

from mylib.tools.steps      import gauss_steps, fat_tailed_steps
from mylib.tools.regression import linear_fit
from mylib.tools.plots      import save_plot, hist_plot, scatter_plot, line_plot, linear_fit_label
from mylib.tools.files      import delete_data

from mylib.mixins.timeseries  import TimeSeries, Returns
from mylib.mixins.risk        import RiskMeasures
from mylib.mixins.generation  import MarketGeneration
from mylib.mixins.files       import DataFiles
from mylib.mixins.plotting    import DrawGraph

from mylib.portfolio  import Portfolio
from mylib.apps.gui   import InteractiveTrj

__all__ = [
    "S_0", "DAYS_PER_YEAR", "T_STUDENT_DOF", "SEED", "ROOT", "INPUT_DATA", "OUTPUT_DATA", "TEMP_DATA", "GENERATORS",
    "TrjPar", "GaussPar", "LinearFit",
    
    "gauss_steps", "fat_tailed_steps",
    "linear_fit",
    "save_plot", "hist_plot", "scatter_plot", "line_plot", "linear_fit_label",
    "delete_data",
    
    "TimeSeries", "Returns", 
    "RiskMeasures", 
    "MarketGeneration", 
    "DataFiles", 
    "DrawGraph",
    
    "Portfolio",
    "InteractiveTrj",
]
