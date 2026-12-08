"""
FINANCE CALCULATIONS

The substance of the whole project hopefully
"""

import scipy as sp
import numpy as np
from .SC_math import qtiles
from .SC_classes import RetPar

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

# Given M vectors of N numbers, returns the max drawdown
def max_drawdown(prices:np.ndarray) -> np.ndarray:

    # Finds the peak, axis=1 means horizontal but accepts 1-line
    peak = np.maximum.accumulate(prices, axis=-1)
    
    # Returns the max drawdown
    drawdown = (prices - peak) / peak
    return np.min(drawdown, axis=-1) 


# Calculates the VaR from given historical returns
def historic_VaR (ret:np.ndarray, capital:float, clvl:float) -> np.ndarray:

    # Check if the threshold is acceptable
    if not 0<= clvl <= 100:
        raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")

    # Select the quantile (uses safety margin percentages)
    loss= -qtiles(ret, 1-clvl/100)

    # Return the value at risk
    return loss*capital

# Calculates the ES from given historical returns
def historic_ES (ret:np.ndarray, capital:float, clvl:float) -> np.ndarray:
    
    # Check if the threshold is acceptable
    if not 0<= clvl <= 100:
        raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")

    # Order the returns horizontally
    ordered = np.sort(ret, axis=-1)

    # Pick how many to average (fix for python numbers)
    N = ret.shape[1]
    n = max(1, int(np.ceil((1 - clvl/100) * N - 1e-9)))

    # Find the mean of those n values
    m = -ordered[:, :n].mean(axis=-1)

    # Return the expected shortfall
    return m*capital

# Calculates the VaR from given gaussian parameters
def parametric_VaR (rp:RetPar, capital:float, clvl:float) -> float:

    # Calculate Z value
    z = sp.norm.ppf(clvl/100)

    # Return the VaR
    return capital*(z*rp.stdevs - rp.means)

# Calculates the ES from given gaussian parameters
def parametric_ES (rp:RetPar, capital:float, clvl:float) -> float:

    # Calculate Z value
    z = sp.norm.ppf(clvl/100)

    # Calculate the gaussian in Z
    phi = sp.norm.pdf(z)

    # Return the ES
    return capital*( rp.stdevs*phi/(1-clvl/100) -rp.means)

