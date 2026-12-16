"""
BASE VIEW

Builds the figure, one slider per parameter and the seed button.
Every app inherits from it and only writes draw().
"""
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button

class BaseView:
    n_panels = 1

    def build(self, params):
        self.fig, axes = plt.subplots(1, self.n_panels, squeeze=False, figsize=(10, 6))
        self.axes = axes[0]
        self.fig.subplots_adjust(bottom=0.15 + 0.05*len(params))
        self.sliders = {
            p.name: Slider(self.fig.add_axes((0.2, 0.08 + 0.05*i, 0.6, 0.03)),
                           p.label, p.lo, p.hi, valinit=p.init, valstep=p.step)
            for i, p in enumerate(params)}
        self.button = Button(self.fig.add_axes((0.4, 0.01, 0.2, 0.05)), "New seed")

    def draw(self, result):
        raise NotImplementedError