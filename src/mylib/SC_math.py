"""
PURE MATH 

More specifically, needed math I made myself that didn't fit anywhere else 
"""

import numpy as np
import scipy as sp
from .SC_global import LinearFit

# Given M sets of N numbers, returns the means
def means (data:np.ndarray) -> np.ndarray:

    if data.ndim == 1:
        # Vectors don't distinguish axis
        return np.mean(data)
    else:
        # axis=1 means horizontal
        return np.mean(data, axis=1)

# Given M sets of N numbers, returns the standard deviations
def stdevs (data:np.ndarray) -> np.ndarray:
    
    if data.ndim == 1:
        # Vectors don't distinguish axis
        return np.std(data)
    else:
        # axis=1 means horizontal, ddof=1 makes unbiased
        return np.std(data, axis=1, ddof=1)

# Given N measurements of M variables, returns the cov matrix
def cov_matrix (data:np.ndarray) -> np.ndarray:

    # ddof=1 makes unbiased
    return np.cov(data, ddof=1)

# Given M vectors of N numbers, returns the given quantiles
def qtiles (data:np.ndarray, value:float) -> np.ndarray:
    
    if data.ndim == 1:
        # Vectors don't distinguish axis
        return np.quantile(data, value)
    else:
        # axis=1 means horizontal       
        return np.quantile(data, value, axis=1)

# Given the vectors for x and y, makes a LS regression
def linear_fit(x: np.ndarray, y: np.ndarray) -> LinearFit:

    # Convert x, y to float arrays for simplicity
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    
    # Check for same vector length, save if valid
    if x.ndim != 1 or x.shape != y.shape:
        raise ValueError("You need two 1D vectors of the same length for a linear fit")
    N = x.size

    # Block if NaN present (would make every result NaN)
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ValueError("Either x or y contains a NaN value")

    # 3 observations needed at least
    if N<3:
        raise ValueError("You need at least 3 observations for a fit")

    # x cannot be constant in a fit
    if np.ptp(x) == 0:
        raise ValueError("x is constant: the slope cannot be estimated")

    # Calculate the avg
    m_x, m_y = means(x), means(y)
    
    # Calculate covariance (matrix 2x2)
    ss = (N-1)*cov_matrix(np.vstack([x,y]))

    # Estimate parameters
    beta = ss[0][1]/ss[0][0]
    alpha = m_y - beta*m_x

    # Calculate square residuals
    rss = np.sum( (y -alpha-beta*x)**2 )

    # Calculate the errors on parameters estimates
    sigma_beta  = np.sqrt( rss/(ss[0][0] * (N-2)) )
    sigma_alpha = np.sqrt( rss/(N-2)*(1/N + m_x**2/(ss[0][0])) )

    # While estimating error, we tolerate sigma_beta=0 and y constant
    with np.errstate(divide="ignore", invalid="ignore"):

        # Calculate R^2
        R2 = 1- rss/(ss[1][1])

        # Calculate the p-value
        p = 2*sp.stats.t.sf(abs(beta/sigma_beta), N-2)

    # Give the results
    return LinearFit(beta, alpha, sigma_beta, sigma_alpha, R2, p, N)