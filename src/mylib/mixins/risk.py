"""
RISK MEASURES

Mixin for calculating various measures of risk for assets and portfolios.
REQUIRES: self.data, self.trj (TrjPar), self.returns (Returns)
"""

import numpy as np
from scipy.stats import norm


class RiskMeasures:

    # Checks that the confidence level is a percentage
    @staticmethod
    def _check_clvl(clvl:float) -> None:

        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")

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
        self._check_clvl(clvl)
    
        # Select the quantile (uses safety margin percentages)
        loss= -np.quantile(self.returns.data, 1-clvl/100, axis=-1, keepdims=True)
        
        # Return the value at risk
        return loss*capital
    
    # Calculates the ES from historical returns
    def historic_ES (self, clvl:float, capital:float|None=1) -> np.ndarray:
        
        # Check if the threshold is acceptable
        self._check_clvl(clvl)
    
        # Order the returns horizontally
        ordered = np.sort(self.returns.data, axis=-1)
    
        # Pick how many to average (fix for python numbers)
        n = max(1, int(np.ceil((1 - clvl/100)*(self.trj.length-1) - 1e-9)))
    
        # Return the expected shortfall
        return -ordered[..., :n].mean(axis=-1, keepdims=True)*capital
    
    # Calculates the VaR from return parameters
    def parametric_VaR (self, clvl:float, capital:float|None=1) -> np.ndarray:

        # Check if the threshold is acceptable
        self._check_clvl(clvl)
            
        # Calculate Z value
        z = norm.ppf(clvl/100)
    
        # Return the VaR
        return capital*(z*self.returns.stdvs() - self.returns.means())
    
    # Calculates the ES from return parameters
    def parametric_ES (self, clvl:float, capital:float|None=1) -> np.ndarray:

        # Check if the threshold is acceptable
        self._check_clvl(clvl)
        
        # Calculate Z value
        z = norm.ppf(clvl/100)
    
        # Calculate the gaussian in Z
        phi = norm.pdf(z)
    
        # Return the ES
        return capital*( self.returns.stdvs()*phi/(1-clvl/100) - self.returns.means())
