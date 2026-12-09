"""
CLASSES

Structured objects for all needs. Usually their mixins are not defined here.
"""

import numpy as np
from typing import Tuple, Optional
from pathlib import Path
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib import pyplot as plt
from .SC_data import DataFiles
from .SC_graphs import save_plot
from .SC_global import DAYS_PER_YEAR
from .SC_finance import RiskMeasures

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
            # axis -1 horizontal, ddof 1 unbiased, keepdims returns (M,1)
            self.means = np.mean(data, axis=-1, keepdims=True)
            self.stdevs= np.std (data, axis=-1, ddof=1, keepdims=True)

        # Parameters given explicitly
        if (means is not None) and (stdevs is not None):
            
            # Makes a column vector (M,1) with the data if float
            if np.ndim(means)  == 1: 
                means  = np.asarray(means,  dtype=float)[:, None]
            if np.ndim(stdevs) == 1: 
                stdevs = np.asarray(stdevs, dtype=float)[:, None]
            self.means, self.stdevs = means, stdevs
        

# Class for market prices of various type
class Asset(RiskMeasures, DataFiles):

    def __init__ (
        self,
        values:np.ndarray|None=None, 
        folder:str|None=None,
        filename:str|None=None
    ):

        # Check for single complete initialization method
        if (values is None) and (folder is None) and (filename is None):
            raise ValueError("Pick at least one initialization for Asset")
        if (values is not None) and ((folder is not None) or (filename is not None)):
            raise ValueError("Pick only one initialization for Asset")
        if (folder is None) != (filename is None):
            raise ValueError("Write both folder and filename to read an Asset from file")
        
        # Initialization from variable
        if values is not None:
            self.data = values

        # Initialization from file
        if (folder is not None) or (filename is not None):
            self.read_CSV(folder=folder, filename=filename)

        # Calculate missing parameters
        self.trj = TrjPar(self.data)
        self.returns = self.data[:, 1:] / self.data[:, :-1] - 1
        self.ret = RetPar(self.returns)
    
    # Draws the trajectories inside the asset, together
    def trj_plot(
        self, 
        ax:Axes | None=None, 
        folder:Path | None=None, 
        filename:str | None=None
    )-> Optional[Tuple[Figure, Axes]]:
        
        # Error check: either both folder and filename are given, or neither
        if (folder is None) != (filename is None):
            raise ValueError("You need both folder and filename, or neither")
            
        # Prepare x axis length
        x_axis = np.linspace(0, (self.trj.length-1)*self.trj.step, self.trj.length)
            
        # Prepare the figure size if not given or if given
        if ax is None:
            fig, ax = plt.subplots(figsize=(20/2.54, 12/2.54))
        else:
            fig = ax.figure
            
        # Plot the trajectories (alpha is transparency)
        ax.plot(x_axis, self.data.T, color="steelblue", alpha=0.2, linewidth=0.6)
            
        # Write a title on the image
        ax.set_title(f"{self.trj.N_trj} trajectories of {self.trj.length} steps (S_0 = {self.data[0,0]})")
            
        # Draw a grid underneath
        ax.grid(True, alpha=0.15)
                
        # If required, save and close the plot
        if folder is not None and filename is not None:
            save_plot(fig, folder, filename)
            return None
        
        # Otherwise, return Figure and Axes as they are
        return fig, ax


