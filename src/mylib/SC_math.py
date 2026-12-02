"""
PURE MATH 

More specifically, needed math I made myself 
that didn't fit anywhere else 
"""

import numpy as np

# Given M sets of N number, returns the means
def means (data:np.ndarray) -> np.ndarray:

    # axis=1 means horizontal
    mu = np.mean(data, axis=1)

    # Returns the vector of all means
    return mu

# Given M sets of N number, returns the standard deviations
def stdevs (data:np.ndarray) -> np.ndarray:

    # axis=1 means horizontal, ddof=1 makes unbiased
    sigma = np.std(data, axis=1, ddof=1)

    # Returns the vector of all stdevs
    return sigma

def qtiles (data:np.ndarray, value:float) -> np.ndarray:
    
    # axis=1 means horizontal
    thr = np.quantile(data, value, axis=1)
    
    # Returns the vector of all percentiles        
    return thr

