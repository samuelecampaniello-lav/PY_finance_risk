"""
GRAPHS PRINTING

To simply plot what you need
"""
from .SC_mat_par import LinearFit
from typing import Tuple, Optional
from pathlib import Path
from matplotlib.axes import Axes
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np


# Saves a figure as folder/filename.png and closes it
def save_plot(fig: Figure, folder: Path, filename: str) -> None:

    # Fit to the image size
    fig.tight_layout()

    # Create the folder if it does not exist
    folder.mkdir(parents=True, exist_ok=True)

    # Save in the chosen folder with chosen name
    fig.savefig(folder / (filename+".png"), dpi=300, bbox_inches="tight")

    # Close the plot
    plt.close(fig)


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
    ax.hist(data, bins="auto", alpha=0.7, color="steelblue")

    # Write a title on the image
    ax.set_title(f"Histogram of {N} datapoints")
    
    # Draw a grid underneath
    ax.grid(alpha=0.15)

    # If required, save and close the plot
    if folder is not None and filename is not None:
        save_plot(fig, folder, filename)
        return None
    
    # Otherwise, return the Axes as it is
    else:
        return fig, ax


# Draws the points (x, y) in the cartesian plane
def scatter_plot(
    x: np.ndarray,
    y: np.ndarray,
    ax: Axes | None = None,
    folder: Path | None = None,
    filename: str | None = None
) -> Optional[Tuple[Figure, Axes]]:

    # Error check: either both folder and filename are given, or neither
    if (folder is None) != (filename is None):
        raise ValueError("You need both folder and filename, or neither")

    # Convert x, y to float arrays for simplicity
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)

    # Error check: two 1D vectors of the same length
    if x.ndim != 1 or x.shape != y.shape:
        raise ValueError("You need two 1D vectors of the same length for a scatter plot")

    # Prepare the figure size if not given or if given
    if ax is None:
        fig, ax = plt.subplots(figsize=(20/2.54, 12/2.54))
    else:
        fig = ax.figure

    # Plot the points (s is pointsize, alpha is transparency)
    ax.scatter(x, y, s=8, color="steelblue", alpha=0.7)

    # Write the axis labels
    if ax.get_xlabel()=="": ax.set_xlabel("x")
    if ax.get_ylabel()=="": ax.set_ylabel("y")

    # Write a title on the image
    ax.set_title(f"Scatter plot of {x.size} points")

    # Draw a grid underneath
    ax.grid(True, alpha=0.15)

    # If required, save and close the plot
    if folder is not None and filename is not None:
        save_plot(fig, folder, filename)
        return None

    # Otherwise, return Figure and Axes as they are
    return fig, ax


# Draws the line y = alpha + beta*x 
def line_plot(
    beta: float,
    alpha: float,
    ax: Axes | None = None,
    folder: Path | None = None,
    filename: str | None = None
    ) -> Optional[Tuple[Figure, Axes]]:

    # Error check: either both folder and filename are given, or neither
    if (folder is None) != (filename is None):
        raise ValueError("You need both folder and filename, or neither")

    # Error check: the parameters must be numbers
    if not (np.isfinite(beta) and np.isfinite(alpha)):
        raise ValueError("Slope and intercept can't be NaN")

    # Prepare the figure size if not given or if given
    if ax is None:
        fig, ax = plt.subplots(figsize=(20/2.54, 12/2.54))
    else:
        fig = ax.figure

    # Draw the line through (0, intercept) with the given slope, spans the whole view
    ax.axline((0.0, alpha), slope=beta, color="red", linewidth=1.5)

    # Write the axis labels
    if ax.get_xlabel()=="": ax.set_xlabel("x")
    if ax.get_ylabel()=="": ax.set_ylabel("y")

    # Draw a grid underneath
    ax.grid(True, alpha=0.15)
    
    # If required, save and close the plot
    if folder is not None and filename is not None:
        save_plot(fig, folder, filename)
        return None
    
    # Otherwise, return Figure and Axes as they are
    return fig, ax

# Builds the legend text of a fit: equation, R^2 and p-value
def linear_fit_label(fit: LinearFit) -> str:

    # Very small p-values are written as "< 0.001"
    p_text = "p < 0.001" if fit.p_value < 0.001 else f"p = {fit.p_value:.3f}"

    # Equation on the first line, R^2 and p-value on the second
    return f"y = {fit.intercept:.3g} + {fit.slope:.3g} x\n$R^2$ = {fit.r2:.3f}, {p_text}"