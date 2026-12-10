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
from .SC_global import DAYS_PER_YEAR, S_0, SEED, GENERATORS
from .SC_finance import RiskMeasures
from .SC_math import TimeSeries
from .SC_random import MarketGeneration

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


class Returns(TimeSeries):

    # Initialization from prices
    def __init__ (self, prices:np.ndarray):
        self.data = np.mean(prices, axis=-1, keepdims=True)

# Class for market prices of various type
class Portfolio(MarketGeneration, DataFiles, TimeSeries, RiskMeasures):

    # Standard initialization, from historical data
    def __init__ (self, data:np.ndarray, 
        dt:float|None=1/DAYS_PER_YEAR):
        
        # Check for data
        if data is None:
            raise ValueError("Missing data in initializing Assets")

        # Calculate missing parameters
        self.data = data
        self.trj = TrjPar(data.shape[0], data.shape[1], dt_y=dt)
        self.returns = Returns(self.data)

    # Initialization from data file
    @classmethod
    def from_file(cls, folder:str, filename:str, 
        dt:float|None=1/DAYS_PER_YEAR
    ) -> Portfolio:

        # Read from .csv file
        data = cls.read_CSV(folder, filename)
        
        return cls(data, dt=dt)

    # Initialization from generator given parameters
    @classmethod
    def from_generator(cls, tp:TrjPar, generator:str, parameters, 
        s_0:float|None=S_0, 
        seed:int|None=SEED  
    ) -> Portfolio:

        # Check if the generator is in the list
        if generator not in GENERATORS:
            raise ValueError(f"Unknown generator called '{generator}'")

        else: 
            # Trasform the str into the method
            mktgen = getattr(cls, generator, None)
            if not callable:
                raise ValueError(f"Generator '{generator}' not found")    

            # Return the Portfolio
            return cls(mktgen(tp, parameters, s_0, seed))


    # Given N measurements of M assets, returns the MxM cov matrix
    def cov_matrix (self) -> np.ndarray:

        # ddof=1 makes unbiased
        return np.cov(self.data, ddof=1)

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


