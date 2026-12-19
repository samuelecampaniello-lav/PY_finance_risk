"""
TRAJECTORIES APP MODEL

Generates a Portfolio from the slider values.
This is the calculations-only side of the coin.
"""
from mylib.params           import TrjPar, GaussPar
from mylib.portfolio        import Portfolio
from mylib.apps.core.params import VisualizerPar

# The parameters needed and the computation done to draw trajectories
class TrajectoriesModel:

    # All parameters used, the class is inherited from core
    params = [
        VisualizerPar("mean",  -0.5,  0.5, 0.10, "Mean (yearly)"),
        VisualizerPar("stdev",    0,    1, 0.15, "Stdev (yearly)"),
        VisualizerPar("days",     3, 1000,  252, "Days",         step=1),
        VisualizerPar("n_trj",    1,  100,   10, "Trajectories", step=1),
    ]


    # The computation of the data to be drawn
    def compute(self, seed:int, mean:float, stdev:float, days:float, n_trj:float) -> Portfolio:

        # Use the generator of your choice
        return Portfolio.fat_tailed_gbm(TrjPar(int(n_trj), int(days)), GaussPar(mean, stdev), seed=seed)
