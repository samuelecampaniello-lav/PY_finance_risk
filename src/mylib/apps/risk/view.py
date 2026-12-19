"""
RISK APP VIEW

Draws trajectories and returns histogram. 
This is the drawing-only side of the coin.
"""
from mylib.apps.core.view import VisualizerView

# Class for visualizing trajectories and VaR/ES
class RiskView(VisualizerView):

    # Choose number of Axes (!=1)
    n_panels = 2

    def draw(self, result):

        # Store the results from the model
        paths, rets, var, es = result

        # Store the axes in the baseview space
        ax_trj, ax_hist = self.axes

        # Clear and draw on the trajectories canva
        ax_trj.clear()
        ax_trj.plot(paths.T, color="steelblue", alpha=0.3)

        # Clear and draw on the histogram canva
        ax_hist.clear()
        ax_hist.hist(rets, bins=80, color="steelblue")

        # Draw vertical lines for VaR and ES
        ax_hist.axvline(-var, color="red", label=f"VaR = {var:.1%}")
        ax_hist.axvline(-es,  color="red", linestyle="--", label=f"ES = {es:.1%}")
        
        # Write the legend
        ax_hist.legend()

        