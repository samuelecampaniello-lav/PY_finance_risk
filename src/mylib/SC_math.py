"""
PURE MATH 

More specifically, needed math I made myself that didn't fit anywhere else 
"""

import numpy as np
import scipy as sp
from .SC_global import LinearFit

# Given M sets of N numbers, returns the means
def means (data:np.ndarray) -> np.ndarray:

    # axis=1 means horizontal
    return np.mean(data, axis=1)

# Given M sets of N numbers, returns the standard deviations
def stdevs (data:np.ndarray) -> np.ndarray:

    # axis=1 means horizontal, ddof=1 makes unbiased
    return np.std(data, axis=1, ddof=1)

# Given N measurements of M variables, returns the cov matrix
def cov_matrix (data:np.ndarray) -> np.ndarray:

    # ddof=1 makes unbiased
    return np.cov(data, ddof=1)

# Given M vectors of N numbers, returns the given quantiles
def qtiles (data:np.ndarray, value:float) -> np.ndarray:
    
    # axis=1 means horizontal       
    return np.quantile(data, value, axis=1)

# Given the vectors for x and y, makes a LS regression
def linear_fit(x: np.ndarray, y: np.ndarray) -> LinearFit:

    # Check for same vector length
    if x.size != y.size:
        raise ValueError("You need the same amount of observations for a fit")

    # Calculate the avg
    m_x, m_y = means(x), means(y)
    
    # Calculate covariance (matrix 2x2)
    ss = (x.size-1)*cov_matrix(np.vstack([x,y]))

    # Estimate parameters
    beta = ss[0][1]/ss[0][0]
    alpha = m_y - beta*m_x

    # Calculate square residuals
    residuals = (y[:]-alpha-beta*x[:])**2
    S2 = np.sum(residuals)/(x.size-2)

    # Calculate the errors on parameters estimates
    sigma_beta  = np.sqrt( S2/(ss[0][0]) )
    sigma_alpha = np.sqrt( S2*(1/(x.size) + m_x**2/(ss[0][0])) )

    # Calculate R^2
    R2 = 1- S2*(x.size-2)/(ss[1][1])

    # Calculate the p-value
    p = 2*sp.t.sf(abs(beta/sigma_beta), x.size-2)

    # Give the results
    return (beta, alpha, sigma_beta, sigma_alpha, R2, p, x.size)