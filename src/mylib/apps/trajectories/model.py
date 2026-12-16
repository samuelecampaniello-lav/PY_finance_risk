"""
TRAJECTORIES MODEL

Generates a Portfolio from the slider values. No plotting here.
"""
from mylib.params import TrjPar, GaussPar
from mylib.portfolio import Portfolio
from mylib.apps.core.params import Param

class TrajectoriesModel:
    params = [
        Param("mean",  -0.5,  0.5, 0.10, "Mean (yearly)"),
        Param("stdev",    0,    1, 0.15, "Stdev (yearly)"),
        Param("days",     3, 1000,  252, "Days",         step=1),
        Param("n_trj",    1,  100,   10, "Trajectories", step=1),
    ]

    def compute(self, seed:int, mean:float, stdev:float, days:float, n_trj:float) -> Portfolio:
        return Portfolio.gbm(TrjPar(int(n_trj), int(days)), GaussPar(mean, stdev), seed=seed)