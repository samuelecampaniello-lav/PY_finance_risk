"""
PLOTS AND GRAPHS

Mixins for drawing various expected graphs from a class.
Complementary plotting options are in tools/plots.py.
"""
import numpy             as     np
import matplotlib.pyplot as     plt
from   typing            import Tuple, Optional, cast
from   pathlib           import Path
from   matplotlib.axes   import Axes
from   matplotlib.figure import Figure
from   mylib.tools.plots import save_plot
from   mylib.params      import TrjPar

# Mixin for drawing Portfolio related graphs from data.
# After the name, annotations allow the use of undefine variable types
class DrawGraph:
    data: np.ndarray
    trj:  TrjPar

    # Draws the trajectories of the assets, together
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
            
        # Prepare the figure size if not given / if given
        if ax is None:
            fig, ax = plt.subplots(figsize=(20/2.54, 12/2.54))
        else:
            fig = cast(Figure, ax.figure)
            
        # Plot the trajectories
        if self.trj.N_trj <= 10:

            # Build the color palette
            colors = plt.cm.tab10(np.linspace(0, 1, self.trj.N_trj))

            # Draw all trajectories, alpha=opaqueness
            for trajectory, color in zip(self.data, colors, strict=False):
                ax.plot(x_axis, trajectory, color=color, alpha=1, linewidth=0.8)

        else:
            # Uniform color and transparency for many trajectories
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

