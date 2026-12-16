"""
RISK VIEW

Draws trajectories and loss histogram. No calculations here.
"""
from mylib.apps.core.view import BaseView

class RiskView(BaseView):
    n_panels = 2

    def draw(self, result):
        paths, losses, var, es = result
        ax_trj, ax_hist = self.axes

        ax_trj.clear()
        ax_trj.plot(paths.T, color="steelblue", alpha=0.3)

        ax_hist.clear()
        ax_hist.hist(losses, bins=80, color="steelblue")
        ax_hist.axvline(var, color="orange", label=f"VaR = {var:.1%}")
        ax_hist.axvline(es,  color="red",    label=f"ES = {es:.1%}")
        ax_hist.legend()