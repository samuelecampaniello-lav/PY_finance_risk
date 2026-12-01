"""
GRAPHS PRINTING

To simply plot what you need
"""

import matplotlib.pyplot as plt
import numpy as np

# Prints M trajectories of length N (MxN matrix), together
def traj_plot (trajectories: np.ndarray, dt:float, N:int, M:int) -> None:
    
    # Prepare x axis length
    x_axis = np.linspace(0, N*dt, N)
    
    # Prepare figure size (corrected inch -> cm)
    plt.figure((20/2.54,12/2.54))
    
    # Plot the trajectories (alpha is transparency)
    plt.plot(x_axis, trajectories.T, "red", alpha=0.2, linewidth=0.6)
    
    # Write a title on the image
    plt.title(f"{M} trajectories of {N} steps (S_0 = {trajectories[0,0]})")
    
    # Draw a grid underneath
    plt.grid(True, alpha=0.15)
    
    # Fit to the image size
    plt.tight_layout()
    
    # Save in the picture folder
    # REMEBER: run programs from scripts/, or paths won't work
    plt.savefig(Path("../pictures") / "trajectories.png", dpi=300, bbox_inches="tight")

