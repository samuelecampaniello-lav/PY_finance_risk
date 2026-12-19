"""
RISK APP MODEL

Simulates a market and computes VaR and ES. 
This is the calculations-only side of the coin.
"""
import numpy                  as np
from   mylib.config           import DAYS_PER_YEAR
from   mylib.params           import TrjPar, GaussPar
from   mylib.portfolio        import Portfolio
from   mylib.apps.core.params import VisualizerPar

class RiskModel:
    
    # All base parameters used 
    params = [VisualizerPar("clvl", 90, 99.9, 99, "Confidence")]


    # Initialization saving the seed
    def __init__(self):
        self.seed:int | None=None


    # Generate the market data
    # Heavy part: only called by compute() when the seed changes
    def simulate(self, seed:int):
        
        # Generate a random Portfolio
        sim = Portfolio.fat_tailed_gbm(TrjPar(100000, DAYS_PER_YEAR+1), GaussPar(0.1, 0.15), seed=seed)
        
        # Store the seed and data
        self.seed, self.paths = seed, sim.data
        
        # Calculate and store the returns
        self.rets = self.paths[:, -1] / self.paths[:, 0] - 1


    # Calculations for when the parameters are changed
    def compute(self, seed:int, clvl:float):

        # Generate the market data again when the seed is changed
        if seed != self.seed:
            self.simulate(seed)

        # Calculate VaR and ES
        var = -np.quantile(self.rets, 1-clvl/100)
        es  = -self.rets[self.rets <= -var].mean()

        # Return the results
        return self.paths[:20], self.rets, var, es

    