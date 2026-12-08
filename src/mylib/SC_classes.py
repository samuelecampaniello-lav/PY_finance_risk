"""
CLASSES

Structured objects for all needs. Usually their mixins are not defined here.
"""
import numpy as np
from .SC_data import read_CSV
from .SC_global import DAYS_PER_YEAR

# Class for parameters of trajectories-like data
class TrjPar:

    def __init__(
        self, 
        data:np.ndarray|None=None, 
        N_trj:int|None=None,
        length:int|None=None,
        dt_y:float|None = 1/DAYS_PER_YEAR
    ):

        # Check for single complete initialization method
        if (data is None) and ((N_trj is None) or (length is None)):
            raise ValueError("Pick at least one initialization for TrjPar")
        if (data is not None) and ((N_trj is not None) or (length is not None)):
            raise ValueError("Pick only one initialization for TrjPar")
        if (N_trj is None) != (length is None):
            raise ValueError("Write all info in initialization for TrjPar")
        
        # Parameters given data
        if data is not None:
            self.N_trj, self.length = data.shape

        # Parameters given explicitly
        if (N_trj is not None) and (length is not None):
            self.N_trj, self.length = N_trj, length
        
        # Set the step manually
        self.step = dt_y

# Class for parameters of returns-like data
class RetPar:

    def __init__(
        self, 
        data:np.ndarray|None=None,
        means:np.ndarray|None=None,
        stdevs:np.ndarray|None=None
    ):

        # Check for single complete initialization method
        if (data is None) and (means is None) and (stdevs is None):
            raise ValueError("Pick at least one initialization for RetPar")
        if (data is not None) and ((means is not None) or (stdevs is not None)):
            raise ValueError("Pick only one initialization for RetPar")
        if (means is None) != (stdevs is None):
            raise ValueError("Write all info in initialization for RetPar")
        
        # Parameters given data
        if data is not None:
            self.means = np.mean(data, axis=-1)
            self.stdevs= np.std (data, axis=-1, ddof=1)

        # Parameters given explicitly
        if (means is not None) and (stdevs is not None):
            self.means, self.stdevs = means, stdevs
        

# Class for market prices of various type
class Asset:

    def __init__ (
        self,
        prices:np.ndarray|None=None, 
        folder:str|None=None,
        filename:str|None=None
    ):

        # Check for single complete initialization method
        if (prices is None) and (folder is None) and (filename is None):
            raise ValueError("Pick at least one initialization for Asset")
        if (prices is not None) and ((folder is not None) or (filename is not None)):
            raise ValueError("Pick only one initialization for Asset")

        # Initialization from variable
        if prices is not None:
            self.prices = prices

        # Initialization from file
        if (folder is not None) or (filename is not None):
            self.prices = read_CSV(filename, folder)

        # Calculate parameters
        self.trj_par = TrjPar(self.prices)
        self.ret_par = RetPar(self.prices[:, 1:] / self.prices[:, :-1] - 1)










