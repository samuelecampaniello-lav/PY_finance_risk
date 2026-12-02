"""
GRAPHS PRINTING

To simply plot what you need
"""
from typing import Tuple, Optional
from pathlib import Path
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np

# Prints a set of trajectories of fixed length, together
def traj_plot (
    trajectories: np.ndarray, 
    dt:float, 
    ax:Axes | None=None, 
    folder:Path | None=None, 
    filename:str | None=None
)-> Optional[Tuple[Figure, Axes]]:

    # Error check: either both folder and filename are given, or neither
    if (folder is None) != (filename is None):
        raise ValueError("You need both folder and filename, or neither")
    
    # Measure matrix size
    M, N = trajectories.shape
    
    # Prepare x axis length
    x_axis = np.linspace(0, (N-1)*dt, N)
    
    # Prepare the figure size if not given or if given
    if ax is None:
        fig, ax = plt.subplots(figsize=(20/2.54, 12/2.54))
    else:
        fig = ax.figure
    
    # Plot the trajectories (alpha is transparency)
    plt.plot(x_axis, trajectories.T, color="red", alpha=0.15, linewidth=0.6)
    
    # Write a title on the image
    plt.title(f"{M} trajectories of {N} steps (S_0 = {trajectories[0,0]})")
    
    # Draw a grid underneath
    plt.grid(True, alpha=0.15)
    
    # If required, save and close the plot
    if folder is not None and filename is not None:
        # Fit to the image size
        fig.tight_layout()

        # Check if the folder exists
        folder.mkdir(parents=True, exist_ok=True)

        # Save in the chosen folder with chosen name
        fig.savefig(folder / (filename+".png"), dpi=300, bbox_inches="tight")

        # Close the plot
        plt.close(fig)
        return None

    # Otherwise, return Figure and Axes as they are
    return fig, ax


# Prints the histogram of one dataset of size N
def hist_plot (
    data:np.ndarray, 
    ax:Axes | None=None, 
    folder:Path | None=None, 
    filename:str | None=None
)-> Optional[Tuple[Figure,Axes]]:

    # Error check: either both folder and filename are given, or neither
    if (folder is None) != (filename is None):
        raise ValueError("You need both folder and filename, or neither")

    # Correct vector format
    data = np.asarray(data).ravel()

    # Measure vector size
    N = data.size

    # Prepare the figure size if not given or if given
    if ax is None:
        fig, ax = plt.subplots(figsize=(20/2.54,12/2.54))
    else:
        fig = ax.figure

    # Plot the actual histogram
    ax.hist(data, bins="auto", density=True, alpha=0.7, color="blue")

    # Write a title on the image
    ax.set_title(f"Histogram of {N} datapoints")
    
    # Draw a grid underneath
    ax.grid(alpha=0.15)

    # If required, save and close the plot
    if folder is not None and filename is not None:
        
        # Fit to the image size
        fig.tight_layout()

        # Check if the folder exists
        folder.mkdir(parents=True, exist_ok=True)
        
        # Save in the chosen folder with chosen name
        fig.savefig(folder / (filename+".png"), dpi=300, bbox_inches="tight")

        # Close the plot
        plt.close(fig)
        return None
    
    # Otherwise, return the Axes as it is
    else:
        return fig, ax
