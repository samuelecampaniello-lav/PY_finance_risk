"""
FINANCE CALCULATIONS

The substance of the whole project hopefully
"""

import numpy as np
from scipy.stats import norm

from .SC_math import TimeSeries
from .SC_random import MarketGeneration
from .SC_data import DataFiles
from .SC_global import DAYS_PER_YEAR, S_0, SEED, GENERATORS
from .SC_fin_par import TrjPar, Returns
from .SC_graph import DrawGraph

# For calculating various measures of risk for assets and portfolios
class RiskMeasures:

    # Given M vectors of N numbers, returns the max drawdown
    def max_drawdown(self) -> np.ndarray:

        # Finds the peak, axis=1 means horizontal but accepts 1-line
        peak = np.maximum.accumulate(self.data, axis=-1)
        
        # Returns the max drawdowns, correctly oriented
        drawdown = (self.data - peak) / peak
        return np.min(drawdown, axis=-1, keepdims=True) 
    
    # Calculates the VaR from historical returns
    def historic_VaR(self, clvl:float, capital:float|None=1) -> np.ndarray:

        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
    
        # Select the quantile (uses safety margin percentages)
        loss= -np.quantile(self.returns.data, 1-clvl/100, axis=-1, keepdims=True)
        
        # Return the value at risk
        return loss*capital
    
    # Calculates the ES from historical returns
    def historic_ES (self, clvl:float, capital:float|None=1) -> np.ndarray:
        
        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
    
        # Order the returns horizontally
        ordered = np.sort(self.returns.data, axis=-1)
    
        # Pick how many to average (fix for python numbers)
        n = max(1, int(np.ceil((1 - clvl/100)*(self.trj.length-1) - 1e-9)))
    
        # Return the expected shortfall
        return -ordered[..., :n].mean(axis=-1, keepdims=True)*capital
    
    # Calcualtes the VaR from return parameters
    def parametric_VaR (self, clvl:float, capital:float|None=1) -> np.ndarray:

        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
            
        # Calculate Z value
        z = norm.ppf(clvl/100)
    
        # Return the VaR
        return capital*(z*self.returns.stdevs - self.returns.means)
    
    # Calculates the ES from return parameters
    def parametric_ES (self, clvl:float, capital:float|None=1) -> np.ndarray:

        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
        
        # Calculate Z value
        z = norm.ppf(clvl/100)
    
        # Calculate the gaussian in Z
        phi = norm.pdf(z)
    
        # Return the ES
        return capital*( self.returns.stdevs*phi/(1-clvl/100) -self.returns.means)


# Class for market prices of various type
class Portfolio(MarketGeneration, DataFiles, TimeSeries, RiskMeasures, DrawGraph):

    # Standard initialization, from historical data
    def __init__ (self, data:np.ndarray, 
        dt:float|None=1/DAYS_PER_YEAR):
        
        # Check for data
        if data is None:
            raise ValueError("Missing data in initializing Assets")

        # Calculate missing parameters
        self.data = data
        self.trj = TrjPar(data.shape[0], data.shape[1], dt_y=dt)
        self.returns = Returns(self.data)

    # Initialization from data file
    @classmethod
    def from_file(cls, folder:str, filename:str, 
        dt:float|None=1/DAYS_PER_YEAR
    ) -> Portfolio:

        # Read from .csv file
        data = cls.read_CSV(folder, filename)
        
        return cls(data, dt=dt)

    # Initialization from generator given parameters
    @classmethod
    def from_generator(cls, tp:TrjPar, generator:str, parameters, 
        s_0:float|None=S_0, 
        seed:int|None=SEED  
    ) -> Portfolio:

        # Check if the generator is in the list
        if generator not in GENERATORS:
            raise ValueError(f"Unknown generator called '{generator}'")

        else: 
            # Trasform the str into the method
            mktgen = getattr(cls, generator, None)
            if mktgen is not callable:
                raise ValueError(f"Generator '{generator}' not found")    

            # Return the Portfolio
            return cls(mktgen(tp=tp, par=parameters, s_0=s_0, seed=seed))


    # Given N measurements of M assets, returns the MxM cov matrix
    def cov_matrix (self) -> np.ndarray:

        # ddof=1 makes unbiased
        return np.cov(self.data, ddof=1)


