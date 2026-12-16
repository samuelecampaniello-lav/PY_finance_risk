"""
BASE APP CONTROLLER

Connects widgets, model and view. Common to all apps.
The model needs params and compute(). 
The view comes from BaseView.
"""
from functools    import partial
from mylib.config import SEED

# Class of the control panel: connects widgets, model and view. Common to all apps.
class Controller:
    
    # Initialize the interactive app
    def __init__(self, model, view):

        # Store the basic information, initialize the parameters
        self.model, self.view = model, view
        self.values = {p.name: p.init for p in model.params}
        self.seed = SEED

        # Build the graphic interface
        view.build(model.params)

        # Update parameter when interaction happens       
        for name, slider in view.sliders.items():
            slider.on_changed(partial(self.on_change, name))

        # Change the seed when button is clicked
        view.button.on_clicked(self.on_seed)

        # Draw the graph according to the parameters
        self.refresh()

    # The reaction when the parameters are changed
    def on_change(self, name, value):

        # The updated values are read 
        self.values[name] = value
        
        # Draw the graph according to the parameters
        self.refresh()

    # The reaction when the seed button is clicked
    def on_seed(self, _):
    
        # The seed is changed
        self.seed += 1

        # Draw the graph according to the new random numbers
        self.refresh()

    # The method for graph drawing
    def refresh(self):

        # The data is computed and then drawn
        self.view.draw(self.model.compute(seed=self.seed, **self.values))

        # The controls are returned to the user
        self.view.fig.canvas.draw_idle()

