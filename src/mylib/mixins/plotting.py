"""
PORTFOLIO GRAPHS

Mixin for drawing the Portfolio itself.
REQUIRES: self.data, self.trj (TrjPar)
"""
from typing import Tuple, Optional
from pathlib import Path
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np
from mylib.tools.plots import save_plot


class DrawGraph:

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
