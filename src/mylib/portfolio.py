"""
PORTFOLIO

The central class: it assembles the mixins and knows how to be built.
It has a whole lot of places to import from,
so keep this page as clean and readable as possible!
"""
# This line allows us to write -> Portfolio even if we're in the process of defining it
# It's treated as a str until later on
# See the other possible approach used in the Returns class
from __future__ import annotations

import numpy                   as     np
from   mylib.config            import DAYS_PER_YEAR, S_0, SEED, GENERATORS
from   mylib.params            import TrjPar, GaussPar, EwmaPar
from   mylib.mixins.tseries    import TimeSeries, Returns, Volatility
from   mylib.mixins.generation import MarketGeneration
from   mylib.mixins.files      import DataFiles
from   mylib.mixins.risk       import RiskMeasures
from   mylib.mixins.graphs     import DrawGraph


# Class for market prices of various assets together
class Portfolio(MarketGeneration, DataFiles, TimeSeries, RiskMeasures, DrawGraph):

    # Standard initialization, from historical data
    def __init__ (self, data:np.ndarray, 
        dt:float=1/DAYS_PER_YEAR, 
        volatility:np.ndarray|None=None
    ):
        
        # Check for data
        if data is None:
            raise ValueError("Missing data in initializing Portfolio")

        # Calculate parameters of assets
        self.data = np.atleast_2d(np.asarray(data, dtype=float))
        self.trj = TrjPar(self.data.shape[0], self.data.shape[1], dt_y=dt)
        self.returns = Returns.from_prices(self.data)

        # Volatility is assumed const if not specified otherwise
        if volatility is None:
            self.volatility = Volatility.from_returns(self.returns)
        else:
            self.volatility = Volatility(volatility)

        # Volatility and returns must have the same geometry
        if self.volatility.data.shape != self.returns.data.shape:
            raise ValueError("Volatility must have the same shape as the returns (M, N-1)")

    # Initialization from data file
    @classmethod
    def from_file(cls, folder:str, filename:str, 
        dt:float=1/DAYS_PER_YEAR
    )-> Portfolio:

        # Read from .csv file
        data = cls.read_CSV(folder, filename)
        
        return cls(data, dt=dt)

    # Initialization from generator given adequate parameters
    @classmethod
    def from_generator(cls, tp:TrjPar, generator:str, 
        parameters:GaussPar|EwmaPar, # add |NewPar when a different generator is created
        corr:np.ndarray|None=None,
        s_0:float=S_0, 
        seed:int=SEED  
    ) -> Portfolio:

        # Check if the generator is in the list
        if generator not in GENERATORS:
            raise ValueError(f"Unknown generator called '{generator}'")

        # Trasform the str into the method
        mktgen = getattr(cls, generator, None)
        if not callable(mktgen):
            raise ValueError(f"Generator '{generator}' not found in MarketGeneration")    

        # The generators already return a Portfolio
        return mktgen(tp, parameters, corr, s_0=s_0, seed=seed)
