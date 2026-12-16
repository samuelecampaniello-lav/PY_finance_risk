"""
RISK APP VIEW

Draws trajectories and loss histogram. 
This is the drawing-only side of the coin.
"""
from mylib.apps.core.view import BaseView

# Class for visualizing trajectories and VaR/ES
class RiskView(BaseView):

    # Select number of Axes
    n_panels = 2

    def draw(self, result):

        # Store the results from the model
        paths, losses, var, es = result

        # Store the axes
        ax_trj, ax_hist = self.axes

        # Clear and draw on the trajectories canva
        ax_trj.clear()
        ax_trj.plot(paths.T, color="steelblue", alpha=0.3)

        # Clear and draw on the histogram canva
        ax_hist.clear()
        ax_hist.hist(losses, bins=80, color="steelblue")

        # Draw vertical lines for VaR and ES
        ax_hist.axvline(var, color="orange", label=f"VaR = {var:.1%}")
        ax_hist.axvline(es,  color="red",    label=f"ES = {es:.1%}")
        
        # Write the legend
        ax_hist.legend()

        