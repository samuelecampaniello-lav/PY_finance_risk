"""
TRAJECTORIES APP MODEL

Generates a Portfolio from the slider values.
This is the calculations-only side of the coin.
"""
from mylib.params           import TrjPar, GaussPar
from mylib.portfolio        import Portfolio
from mylib.apps.core.params import SliderPar

# The parameters needed and the computation done to draw trajectories
class TrajectoriesModel:

    # All parameters used, the class is inherited from core
    params = [
        SliderPar("mean",  -0.5,  0.5, 0.10, "Mean (yearly)"),
        SliderPar("stdev",    0,    1, 0.15, "Stdev (yearly)"),
        SliderPar("days",     3, 1000,  252, "Days",         step=1),
        SliderPar("n_trj",    1,  100,   10, "Trajectories", step=1),
    ]

    # The computation of the data to be drawn
    def compute(self, seed:int, mean:float, stdev:float, days:float, n_trj:float) -> Portfolio:

        # Use the generator of your choice
        return Portfolio.gbm(TrjPar(int(n_trj), int(days)), GaussPar(mean, stdev), seed=seed)