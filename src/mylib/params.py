"""
PARAMETER CLASSES

Small classes containing sets of parameters.
They must depend on nothing but config, 
so that every other file can import them.
"""
import numpy        as     np
from   numpy.typing import ArrayLike
from   typing       import NamedTuple
from   mylib.config import DAYS_PER_YEAR, EWMA_DECAY


# Class for parameters of trajectories-like data
class TrjPar():

    # Initialize from explicit values
    def __init__(self, N_trj:int, length:int, dt_y:float = 1/DAYS_PER_YEAR):

        # Check for complete initialization
        if (N_trj is None) or (length is None):
            raise ValueError("Write all info in initialization for TrjPar")

        # Check for positive parameters
        if N_trj < 1 or length < 1:
            raise ValueError("N_trj and length must be at least 1")

        # Parameters given explicitly
        self.N_trj, self.length = N_trj, length
        
        # Set the step manually
        self.step = dt_y


# Class for parameters of gaussian-like returns
class GaussPar():

    # Initialize from explicit values, fix shape if necessary
    # ArrayLike makes indistinguishable for error checking floats and ndarrays
    def __init__(self, means:ArrayLike, stdevs:ArrayLike):

        # Check for complete initialization
        if (means is None) or (stdevs is None):
            raise ValueError("Write all info in initialization for GaussPar")

        # Parameters given explicitly
        means  = np.asarray(means,  dtype=float)
        stdevs = np.asarray(stdevs, dtype=float)

        # Check for acceptable parameters
        if not (np.isfinite(means).all() and np.isfinite(stdevs).all()):
            raise ValueError("Means and stdevs must be finite")
        if (stdevs < 0).any():
            raise ValueError("Stdevs cannot be negative")

        # Impose correct parameter geometry
        if   means.ndim  == 0: means  = means.reshape(1, 1)
        elif means.ndim  == 1: means  = means[:, None]

        if   stdevs.ndim == 0: stdevs = stdevs.reshape(1, 1)
        elif stdevs.ndim == 1: stdevs = stdevs[:, None]

        # Return error when incompatible geometries
        if means.shape != stdevs.shape or means.ndim != 2 or means.shape[1] != 1:
            raise ValueError("Means and Stdevs must have shape (M, 1)")

        # Store the parameters
        self.means = means
        self.stdevs = stdevs


# Class for parameters of exponential weighted moving average model
class EwmaPar():

    # Initialize from explicit values, fix shape if necessary
    # ArrayLike makes indistinguishable for error checking floats and ndarrays
    def __init__(self, gauss_par_0:GaussPar, decay:ArrayLike=EWMA_DECAY):

        # Check for complete initialization
        if (gauss_par_0 is None) or (decay is None):
            raise ValueError("Write all info in initialization for EwmaPar")

        # Parameters given explicitly
        decay = np.asarray(decay, dtype=float)

        # Check for acceptable parameters
        if not np.isfinite(decay).all():
            raise ValueError("Lambda (decay) must be finite")
        if (decay < 0).any():
            raise ValueError("Lambda (decay) cannot be negative")

        # Impose correct parameter geometry
        if   decay.ndim  == 0: decay  = decay.reshape(1, 1)
        elif decay.ndim  == 1: decay  = decay[:, None]

        # Return error when incompatible geometries
        if decay.ndim != 2 or decay.shape[1] != 1:
            raise ValueError("Lambda (decay) must have shape (M, 1)")

        if (decay < 0).any() or (decay > 1).any():
            raise ValueError("Lambda (decay) must be between 0 and 1")

        # Store the parameters
        self.gauss = gauss_par_0
        self.decay = decay


# Results of a least squares linear fit (WIP)
class LinearFit(NamedTuple):
    slope: float
    intercept: float
    slope_err: float            # standard error of the slope
    intercept_err: float        # standard error of the intercept
    r2: float
    p_value: float              # test of slope = 0
    n: int                      # number of points
