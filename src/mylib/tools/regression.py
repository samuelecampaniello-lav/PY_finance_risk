"""
REGRESSIONS

Pure math on vectors, independent of Portfolio
"""

import numpy as np
from scipy import stats
from mylib.params import LinearFit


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

    # Calculate the avg (plain numbers: x and y are 1D)
    m_x = np.mean(x)
    m_y = np.mean(y)
    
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
        p = 2*stats.t.sf(abs(beta/sigma_beta), N-2)

    # Give the results
    return LinearFit(beta, alpha, sigma_beta, sigma_alpha, R2, p, N)
