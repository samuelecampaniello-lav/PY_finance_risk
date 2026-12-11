"""
TIME SERIES

Mixin giving statistics of M series of N numbers (one series per row).
REQUIRES: self.data  (matrix M x N)
"""

import numpy as np
from scipy import stats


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
        return stats.skew(self.data, axis=-1, bias=False, keepdims=True)

    # Given M sets of N numbers, returns the excess kurtosis
    def kurts(self) -> np.ndarray:

        # Fisher = excess kurtosis
        return stats.kurtosis(self.data, axis=-1, fisher=True, bias=False, keepdims=True)

    # Given M vectors of N numbers, returns the given quantiles
    def qtils (self, value:float) -> np.ndarray:

        # Check if the threshold is acceptable
        if not 0<= value <= 1:
            raise ValueError(f"Quantile must be between 0 and 1, got {value}")
                
        # axis=1 means horizontal but accepts 1-line    
        return np.quantile(self.data, value, axis=-1, keepdims=True)

    # Given M vectors of N numbers, calculates all simple returns
    def rtrns (self) -> np.ndarray:
        
        # Remember: P(t+1) = (1+r)*P(t) -> N-1 returns
        return self.data[:, 1:] / self.data[:, :-1] - 1

    # Given M vectors of N numbers, calculates all log returns
    def log_rtrns (self) -> np.ndarray:
        
        # Remember: P(t+1) = exp(r)*P(t) -> N-1 log returns
        return np.log(self.data[:, 1:] / self.data[:, :-1])


# Class of returns from a Portfolio: a TimeSeries whose .data are the returns themselves
class Returns(TimeSeries):

    # Direct initialization, from M series of returns
    def __init__ (self, data:np.ndarray):

        self.data = np.atleast_2d(np.asarray(data, dtype=float))

    # Initialization from prices
    @classmethod
    def from_prices (cls, prices:np.ndarray) -> "Returns":

        prices = np.atleast_2d(np.asarray(prices, dtype=float))
        return cls(prices[:, 1:] / prices[:, :-1] - 1)
