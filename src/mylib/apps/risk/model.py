"""
RISK MODEL

Simulates the market and computes VaR and ES. No plotting here.
"""
import numpy as np
from mylib.config import DAYS_PER_YEAR
from mylib.params import TrjPar, GaussPar
from mylib.portfolio import Portfolio
from mylib.apps.core.params import Param

class RiskModel:
    params = [Param("clvl", 90, 99.9, 99, "Confidence")]

    def __init__(self):
        self.seed = None

    # Heavy part: only needed when the seed changes
    def simulate(self, seed:int):
        sim = Portfolio.fat_tailed_gbm(TrjPar(10_000, DAYS_PER_YEAR+1), GaussPar(0.1, 0.15), seed=seed)
        self.seed, self.paths = seed, sim.data
        self.losses = 1 - self.paths[:, -1] / self.paths[:, 0]

    def compute(self, seed:int, clvl:float):
        if seed != self.seed:
            self.simulate(seed)
        var = np.quantile(self.losses, clvl / 100)
        es  = self.losses[self.losses >= var].mean()
        return self.paths[:20], self.losses, var, es

    