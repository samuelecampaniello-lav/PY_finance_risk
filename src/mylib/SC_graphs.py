"""
GRAPHS PRINTING

To simply plot what you need
"""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

# Prints a set of trajectories of fixed length, together
def traj_plot (trajectories: np.ndarray, dt:float, folder:Path, filename:str) -> None:

    # Measure matrix size
    M, N = trajectories.shape
    
    # Prepare x axis length
    x_axis = np.linspace(0, (N-1)*dt, N)
    
    # Prepare figure size (corrected inch -> cm)
    plt.figure(figsize=(20/2.54,12/2.54))
    
    # Plot the trajectories (alpha is transparency)
    plt.plot(x_axis, trajectories.T, color="red", alpha=0.15, linewidth=0.6)
    
    # Write a title on the image
    plt.title(f"{M} trajectories of {N} steps (S_0 = {trajectories[0,0]})")
    
    # Draw a grid underneath
    plt.grid(True, alpha=0.15)
    
    # Fit to the image size
    plt.tight_layout()

    # Check if the folder exists
    folder.mkdir(parents=True, exist_ok=True)
    
    # Save in the chosen folder with chosen name
    plt.savefig(folder / (filename+".png"), dpi=300, bbox_inches="tight")

    # Close the plot
    plt.close()

