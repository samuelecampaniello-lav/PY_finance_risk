"""
GRAPHIC USER INTERFACE

The classes and other tools to manage the interactive scripts
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import Button, TextBox
from .SC_global import DAYS_PER_YEAR, ROOT
from .SC_graphs import save_plot

# Interactive window: the sliders set the parameters of a brownian motion and the trajectories are redrawn
class InteractiveTrj:


    # Builds the window and connects the controls; "model" is the function that simulates the motion
    def __init__(self, model, value_0: float = 100.0, seed: int = 273):

        # Store the simulation function, must have the signature of abm / gbm
        self.model = model
        # Starting price
        self.value_0 = value_0
        # Time step, in years
        self.dt = 1/DAYS_PER_YEAR
        # Seed of the random numbers: it changes with the button, not with a slider
        self.seed = seed
        # Saved image counter
        self.saved_count = 0

        # Create the figure with the plot area, with controls at the bottom
        self.fig, self.ax = plt.subplots(figsize=(20/2.54, 12/2.54))
        self.fig.subplots_adjust(bottom=0.34)

        # Each control lives in its own small axes: [left, bottom, width, height] in figure percentage
        # Textboxes for the yearly mean, stdev, days, trajectories
        self.tb_mean = TextBox(self.fig.add_axes([0.15, 0.24, 0.65, 0.03]), "Mean (yearly)", initial=0.07)
        self.tb_stdev= TextBox(self.fig.add_axes([0.15, 0.19, 0.65, 0.03]), "Stdev (yearly)",initial=0.15)
        self.tb_days = TextBox(self.fig.add_axes([0.15, 0.14, 0.65, 0.03]), "Days",          initial=DAYS_PER_YEAR)
        self.tb_traj = TextBox(self.fig.add_axes([0.15, 0.09, 0.65, 0.03]), "Trajectories",  initial=20)
        
        # Button that changes the random numbers generation
        self.b_seed = Button(self.fig.add_axes([0.15, 0.03, 0.3, 0.03]), "New seed")

        # Button to save the picture
        self.b_save = Button(self.fig.add_axes([0.5, 0.03, 0.3, 0.03]), "Save picture")

        # Connect every slider to the redraw method: it runs each time the slider moves
        for tb in (self.tb_mean, self.tb_stdev, self.tb_days, self.tb_traj):
            tb.on_submit(self.redraw)
        
        # Connect the buttons to their method
        self.b_seed.on_clicked(self.new_seed)
        self.b_save.on_clicked(self.save_pic)

        # Draw the first picture to conclude initialization
        self.redraw()


    # Redraws the plot with the current values of the controls
    def redraw(self, _=None) -> None:

        # Read all the controls (converted txt -> numbers)
        try:
            mean, stdev = float(self.tb_mean.text), float(self.tb_stdev.text), 
            days, n_traj = int(self.tb_days.text), int(self.tb_traj.text)
        
        # Require the text to be numbers
        except ValueError:
            print("You must write a number in the box")
        
        # Simulate the time range and the trajectories
        t = np.arange(days)
        paths = self.model(self.value_0, mean, stdev, self.dt, days, n_traj, self.seed)

        # Clear the old drawing
        self.ax.clear()

        # Draw the trajectories
        self.ax.plot(t, paths.T, color="steelblue", linewidth=0.8, alpha=0.2)

        # Write a title with the current parameters
        self.ax.set_title(f"{n_traj} trajectories of {days} days (mean {mean:.2f}, stdev {stdev:.2f})")

        # Draw a grid underneath
        self.ax.grid(True, alpha=0.15)

        # Ask the window to repaint itself
        self.fig.canvas.draw_idle()


    # Changes the seed and redraws (the button passes the click event, which is not needed)
    def new_seed(self, _) -> None:

        # Next seed
        self.seed += 1
        
        # Redraw with the new random numbers
        self.redraw()


    # Saves the shown picture
    def save_pic(self, _) -> None:

        # Increase the counter
        self.saved_count +=1

        # Compose the name
        filename = "IntTrj_"+str(self.saved_count)+".png"

        # Create a list for simplicity
        l=[self.tb_mean.ax, self.tb_stdev.ax, self.tb_days.ax, self.tb_traj.ax, self.b_seed.ax, self.b_save.ax]

        # Hide the widgets
        for ax in l:
            ax.set_visible(False)

        # Fix size and save
        #self.fig.tight_layout()
        self.fig.savefig(ROOT / "pictures" / filename, dpi=300, bbox_inches="tight")

        # Show the widgets again
        for ax in l:
            ax.set_visible(True)

        # Reprise controls
        self.fig.canvas.draw_idle()


    # Shows the window and waits for the user (returns when the window is closed)
    def show(self) -> None:

        # Start the event loop
        plt.show()
