"""
PURE MATH 

More specifically, needed math I made myself that didn't fit anywhere else 
"""

import numpy as np
import scipy as sp
from .SC_graph import LinearFit

class TimeSeries:

    # Given M series of N numbers, returns the M means
    def means (self) -> np.ndarray:

        # axis=1 means horizontal but accepts 1-line
        return np.mean(self.data, axis=-1, keepdims=True)

    # Given M sets of N numbers, returns the M standard deviations
    def stdvs (self) -> np.ndarray:
        
        # ddof=1 makes unbiased
        return np.std(self.data, axis=-1, ddof=1, keepdims=True)
    
    # Given M sets of N numbers, returns the skewness
    def skews(self) -> np.ndarray:

        # Bias removed
        return sp.stats.skew(self.data, axis=-1, bias=False, keepdims=True)

    # Given M sets of N numbers, returns the excess kurtosis
    def kurts(self) -> np.ndarray:

        # Fisher = excess kurtosis
        return sp.stats.kurtosis(self.data, axis=-1, fisher=True, bias=False, keepdims=True)

    # Given M vectors of N numbers, returns the given quantiles
    def qtils (self, value:float) -> np.ndarray:

        # Check if the threshold is acceptable
        if not 0<= value <= 100:
            raise ValueError(f"Quantile must be between 0 and 1, got {value}")
                
        # axis=1 means horizontal but accepts 1-line    
        return np.quantile(self.data, value, axis=-1, keepdims=True)

    # Given M vectors of N numbers, calculates all simple returns
    def rtrns (self) -> np.ndarray:
        
        # Remember: P(t+1) = exp(r)*P(t) -> N-1 returns
        return self.data[:, 1:] / self.data[:, :-1] - 1

    # Given M vectors of N numbers, calculates all log returns
    def log_rtrns (self) -> np.ndarray:
        
        # Remember: P(t+1) = exp(r)*P(t) -> N-1 log returns
        return np.log(self.data[:, 1:] / self.data[:, :-1])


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
    m_x = np.mean(x, axis=-1, keepdims=True)
    m_y = np.mean(y, axis=-1, keepdims=True)
    
    # Calculate covariance (matrix 2x2)
    ss = (N-1)* np.cov(np.vstack([x,y]), ddof=1)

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