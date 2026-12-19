"""
BASE APP CONTROLLER

Connects widgets, model and view. Common to all apps.
The model needs params and compute(). 
The view comes from BaseView.
"""
from functools    import partial
from mylib.config import SEED

# Class of the control panel: connects widgets, model and view. Common to all apps.
class VisualizerController:
    
    # Initialize the interactive app
    # Model is a class, specific for needed calculations
    # View is a specific class too, inheriting the base view
    def __init__(self, model, view):

        # Store the basic information, initialize the parameters
        self.model, self.view = model, view

        # Create the dictionary for parameters
        self.values = {p.name: p.init for p in model.params}
        
        # Store the seed
        self.seed = SEED

        # Build the graphic and input interface with the specific parameters
        view.build(model.params)

        # Update parameter when interaction happens       
        for name, textbox in view.textboxes.items():
            
            # When the content of the box is changed, run "on_change"
            # partial() specifies the value of the first parameter and returns a function
            textbox.on_submit(partial(self.on_change, name))

        # Run "on_seed" when button is clicked
        view.button.on_clicked(self.on_seed)

        # Draw the graph according to the parameters
        self.refresh()


    # The reaction when the parameters are changed
    # The name is the parameter identifier
    def on_change(self, name, value):

        # The updated value is substituted in the value dictionary
        try:
            self.values[name] = float(value)
        except ValueError:
            return
        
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

        # The graph is drawn with data calculated by the model
        self.view.draw(self.model.compute(seed=self.seed, **self.values))

        # The controls are returned to the user
        self.view.fig.canvas.draw_idle()

