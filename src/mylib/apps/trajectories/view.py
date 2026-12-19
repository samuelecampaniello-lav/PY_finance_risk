"""
TRAJECTORIES APP VIEW

Draws the trajectories of the Portfolio.
This is the drawing-only side of the coin.
"""
from mylib.apps.core.view import VisualizerView
from mylib.portfolio      import Portfolio

# Class for visualizing generated trajectories
class TrajectoriesView(VisualizerView):

    # Method for drawing trajectories, inherited as incomplete
    def draw(self, result:Portfolio):

        # Choice of the canva
        ax = self.axes[0]
        
        # Clearing of the canva
        ax.clear()

        # Plotting of the trajectories
        result.trj_plot(ax=ax)