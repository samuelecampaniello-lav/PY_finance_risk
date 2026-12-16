"""
TRAJECTORIES VIEW

Draws the trajectories of the Portfolio. No calculations here.
"""
from mylib.apps.core.view import BaseView
from mylib.portfolio import Portfolio

class TrajectoriesView(BaseView):

    def draw(self, result:Portfolio):
        ax = self.axes[0]
        ax.clear()
        result.trj_plot(ax=ax)