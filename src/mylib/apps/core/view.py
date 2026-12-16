"""
BASE APP VIEW

Builds the Figure with its Axes, one slider per parameter and the seed button.
Every app inherits this and only writes draw().
"""
import matplotlib.pyplot  as     plt
from   matplotlib.widgets import Slider, Button

# Class for generic graphic interface
class BaseView:

    # Set number of Axes
    n_panels = 1

    # Method for constructing the interface
    def build(self, params):

        # Creation and storage of the pyplot figure
        self.fig, axes = plt.subplots(1, self.n_panels, squeeze=False, figsize=(10, 6))
        self.axes = axes[0]
        
        # Creation of subplot for the controls
        self.fig.subplots_adjust(bottom=0.15 + 0.05*len(params))

        # Drawing of all sliders
        self.sliders = {
            
            # The array states (left, bottom, width, height)
            p.name: Slider(self.fig.add_axes((0.2, 0.08 + 0.05*i, 0.6, 0.03)),
                           p.label, p.lo, p.hi, valinit=p.init, valstep=p.step)
            
            for i, p in enumerate(params)}
        
        # Drawing the seed button
        self.button = Button(self.fig.add_axes((0.4, 0.01, 0.2, 0.05)), "New seed")

    # Method for drawing the graph, to be found in the specific app
    def draw(self, result):
        raise NotImplementedError