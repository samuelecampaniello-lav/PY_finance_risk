"""
FINANCIAL PARAMETERS

Classes containing various types of financial aggregations
"""
import numpy as np
from .SC_global import DAYS_PER_YEAR
from .SC_math import TimeSeries


# Class for parameters of trajectories-like data
class TrjPar():

    def __init__(self, N_trj:int, length:int, dt_y:float|None = 1/DAYS_PER_YEAR ):

        # Check for complete initialization
        if (N_trj is None) or (length is None):
            raise ValueError("Write all info in initialization for TrjPar")

        # Parameters given explicitly
        if (N_trj is not None) and (length is not None):
            self.N_trj, self.length = N_trj, length
        
        # Set the step manually
        self.step = dt_y

# Class for parameters of gaussian-like returns
class GaussPar():

    def __init__(self, means:np.ndarray, stdevs:np.ndarray ):

        # Check for complete initialization
        if (means is None) != (stdevs is None):
            raise ValueError("Write all info in initialization for RetPar")

        # Parameters given explicitly
        if (means is not None) and (stdevs is not None):
            means  = np.asarray(means,  dtype=float)
            stdevs = np.asarray(stdevs, dtype=float)

        # Impose correct parameter geometry
        if   means.ndim  == 0: means  = means.reshape(1, 1)
        elif means.ndim  == 1: means  = means[:, None]

        if   stdevs.ndim == 0: stdevs = stdevs.reshape(1, 1)
        elif stdevs.ndim == 1: stdevs = stdevs[:, None]

        # Return error when incompatible geometries
        if means.shape != stdevs.shape or means.ndim != 2 or means.shape[1] != 1:
            raise ValueError("means and stdevs must have shape (M, 1)")

        # Store the parameters
        self.means = means
        self.stdevs = stdevs


# Class of returns from a Portfolio
class Returns(TimeSeries):

    # Initialization from prices ADD DIRECT INITIALIZATION
    def __init__ (self, prices:np.ndarray):

        
        self.data = np.mean(prices, axis=-1, keepdims=True)

