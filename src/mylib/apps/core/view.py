"""
BASE APP VIEW

Builds the Figure with its Axes, one slider per parameter and the seed button.
Every app inherits this and only writes draw().
"""
import matplotlib.pyplot  as     plt
from   matplotlib.widgets import TextBox, Button

# Class for generic graphic interface
class VisualizerView:

    # Set number of Axes. Might be changed in specific apps
    n_panels = 1


    # Method for constructing the interface
    def build(self, params):

        # Creation and storage of the pyplot figure
        self.fig, axes = plt.subplots(1, self.n_panels, squeeze=False, figsize=(20/2.54, 12/2.54))
        self.axes = axes[0]
        
        # Creation of subplot for the controls
        self.fig.subplots_adjust(bottom=0.15 + 0.05*len(params))

        # Creation of the dictionary for textboxes
        self.textboxes = {

            # Creating all textboxes
            # The name is the same as in controller
            # The array states (left, bottom, width, height)
            p.name: TextBox(self.fig.add_axes((0.2, 0.08 + 0.05*i, 0.3, 0.035)),
                           p.label, initial=p.init)
            for i, p in enumerate(params)}
        
        # Creating the seed button
        self.button = Button(self.fig.add_axes((0.4, 0.01, 0.3, 0.035)), "New seed")


    # Method for drawing the graph, to be implemented in the specific app
    def draw(self, result):
        raise NotImplementedError