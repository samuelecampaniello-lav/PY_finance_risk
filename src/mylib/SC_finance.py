"""
FINANCE CALCULATIONS

The substance of the whole project hopefully
"""

import numpy as np
from scipy.stats import norm

# Given market prices, calculates all simple returns
def returns (prices:np.ndarray) -> np.ndarray:
    
    # Remember: P(t+1) = (1+R)*P(t)
    Results = prices[:, 1:] / prices[:, :-1] - 1

    # Return the whole matrix
    return Results

# Given market prices, calculates all log returns
def log_returns (prices:np.ndarray) -> np.ndarray:
    
    # Remember: P(t+1) = exp(r)*P(t)
    results = np.log(prices[:, 1:] / prices[:, :-1])

    # Return the whole matrix
    return results


# For calculating various measures of risk for assets and portfolios
class RiskMeasures:

    # Given M vectors of N numbers, returns the max drawdown
    def max_drawdown(self) -> np.ndarray:

        # Finds the peak, axis=1 means horizontal but accepts 1-line
        peak = np.maximum.accumulate(self.data, axis=-1)
        
        # Returns the max drawdown
        drawdown = (self.data - peak) / peak
        return np.min(drawdown, axis=-1) 
    
    # Calculates the VaR from historical returns
    def historic_VaR(self, clvl:float, capital:float|None=1) -> np.ndarray:

        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
    
        # Select the quantile (uses safety margin percentages)
        loss= -np.quantile(self.returns, 1-clvl/100, axis=-1)
        
        # Return the value at risk
        return loss*capital
    
    # Calculates the ES from historical returns
    def historic_ES (self, clvl:float, capital:float|None=1) -> np.ndarray:
        
        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
    
        # Order the returns horizontally
        ordered = np.sort(self.returns, axis=-1)
    
        # Pick how many to average (fix for python numbers)
        n = max(1, int(np.ceil((1 - clvl/100)*(self.trj.length-1) - 1e-9)))
    
        # Return the expected shortfall
        return -ordered[..., :n].mean(axis=-1)*capital
    
    # Calcualtes the VaR from return parameters
    def parametric_VaR (self, clvl:float, capital:float|None=1) -> np.ndarray:

        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
            
        # Calculate Z value
        z = norm.ppf(clvl/100)
    
        # Return the VaR
        return capital*(z*self.ret.stdevs - self.ret.means)
    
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
        return capital*( self.ret.stdevs*phi/(1-clvl/100) -self.ret.means)


