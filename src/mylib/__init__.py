"""
MYLIB: PERSONAL LIBRARY

Only public API here: inside the package, always import from the precise module, 
never from here.

Layers (each one imports only from the ones before it in this list):
config -> params -> tools/ -> ml/ -> mixins/ -> portfolio -> investment -> apps/

Inside apps/ (each one imports only from the layers before it, apps never import from each other):
core/params -> core/view, core/controller -> <app>/model, <app>/view
"""

from mylib.config                  import S_0, DAYS_PER_YEAR, T_STUDENT_DOF, EWMA_DECAY, SEED, ROOT, INPUT_DATA, OUTPUT_DATA, TEMP_DATA, GENERATORS, DATA_FOLDERS
from mylib.params                  import TrjPar, GaussPar, EwmaPar, LinearFit

from mylib.tools.files             import validate_path, delete_data
from mylib.tools.fit               import linear_fit
from mylib.tools.plots             import save_plot, hist_plot, scatter_plot, line_plot, linear_fit_label
from mylib.tools.random            import gauss_steps, fat_tailed_steps, corr_gauss_steps, corr_fat_tailed_steps

from mylib.ml.evaluation           import time_split, rmse
from mylib.ml.features             import vol_feature_names, vol_dataset
from mylib.ml.models               import make_models

from mylib.mixins.files            import DataFiles
from mylib.mixins.generation       import MarketGeneration
from mylib.mixins.graphs           import DrawGraph
from mylib.mixins.risk             import RiskMeasures
from mylib.mixins.tseries          import TimeSeries, Returns, Volatility

from mylib.portfolio               import Portfolio
from mylib.investment              import Investment

from mylib.apps.core.params        import VisualizerPar
from mylib.apps.core.controller    import VisualizerController
from mylib.apps.core.view          import VisualizerView

from mylib.apps.risk.model         import RiskModel
from mylib.apps.risk.view          import RiskView

from mylib.apps.trajectories.model import TrajectoriesModel
from mylib.apps.trajectories.view  import TrajectoriesView

__all__ = [
    "S_0", "DAYS_PER_YEAR", "T_STUDENT_DOF", "EWMA_DECAY", "SEED", "ROOT", "INPUT_DATA", "OUTPUT_DATA", "TEMP_DATA", "GENERATORS", "DATA_FOLDERS",
    "TrjPar", "GaussPar", "EwmaPar", "LinearFit",

    "validate_path","delete_data",
    "linear_fit",
    "save_plot", "hist_plot", "scatter_plot", "line_plot", "linear_fit_label",
    "gauss_steps", "fat_tailed_steps", "corr_gauss_steps", "corr_fat_tailed_steps",

    "time_split", "rmse",
    "vol_feature_names", "vol_dataset",
    "make_models",

    "DataFiles", 
    "MarketGeneration",
    "DrawGraph",
    "RiskMeasures", 
    "TimeSeries", "Returns", "Volatility",
    
    "Portfolio",
    "Investment",

    "VisualizerPar",
    "VisualizerController",
    "VisualizerView",

    "RiskModel",
    "RiskView",

    "TrajectoriesModel",
    "TrajectoriesView"
]
