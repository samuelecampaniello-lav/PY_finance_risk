"""
GRAPHIC USER INTERFACE

The classes and other tools to manage the interactive scripts.
Probably will remain at the "top" of the import hierarchy.
"""
import numpy              as     np
import matplotlib.pyplot  as     plt
from   matplotlib.widgets import Button, TextBox
from   mylib.config       import DAYS_PER_YEAR, S_0, ROOT, SEED
from   mylib.params       import TrjPar, GaussPar


# Interactive window: the sliders set the parameters of a brownian motion and the trajectories are redrawn
class InteractiveTrj:

    # Builds the window and connects the controls 
    # "model" is the function that simulates the motion: 
    # it must have the signature of Portfolio.abm and return a Portfolio
    def __init__(self, model, s_0: float|None = S_0, seed:int |None=SEED):

        # Store the generating function
        self.model = model
        
        # Declare parameters with an initial value
        self.value_0     = s_0
        self.seed        = seed
        self.saved_count = 0
        self.trj         = TrjPar  (N_trj=20,  length=DAYS_PER_YEAR)
        self.ret         = GaussPar(means=0.1, stdevs=0.15)

        # Create the figure with the plot area on top and controls at the bottom
        self.fig, self.ax = plt.subplots(figsize=(20/2.54, 12/2.54))
        self.fig.subplots_adjust(bottom=0.34)

        # Each control lives in its own small axes: [left, bottom, width, height] in figure percentage
        # Textboxes for the yearly mean, stdev, days, trajectories (the text must be a string)
        self.tb_mean = TextBox(self.fig.add_axes([0.15, 0.24, 0.3, 0.035]), "Mean (yearly)", initial=str(self.ret.means[0,0]))
        self.tb_stdev= TextBox(self.fig.add_axes([0.15, 0.19, 0.3, 0.035]), "Stdev (yearly)",initial=str(self.ret.stdevs[0,0]))
        self.tb_days = TextBox(self.fig.add_axes([0.15, 0.14, 0.3, 0.035]), "Days",          initial=str(self.trj.length))
        self.tb_traj = TextBox(self.fig.add_axes([0.15, 0.09, 0.3, 0.035]), "Trajectories",  initial=str(self.trj.N_trj))
        
        # Button that changes the random numbers generation
        self.b_seed = Button(self.fig.add_axes([0.15, 0.03, 0.3, 0.035]), "New seed")

        # Button to save the picture
        self.b_save = Button(self.fig.add_axes([0.5, 0.03, 0.3, 0.035]), "Save picture")

        # Connect every textbox to the redraw method, so that it runs each time the text is submitted
        for tb in (self.tb_mean, self.tb_stdev, self.tb_days, self.tb_traj):
            tb.on_submit(self.redraw)
        
        # Connect the buttons to their respective method
        self.b_seed.on_clicked(self.new_seed)
        self.b_save.on_clicked(self.save_pic)

        # Draw the first picture to conclude initialization
        self.redraw()

    # Redraws the plot with the current values of the controls
    def redraw(self, _=None):

        # Read all the controls (convert txt -> numbers)
        try:
            ret = GaussPar(means=float(self.tb_mean.text), stdevs=float(self.tb_stdev.text))
            trj = TrjPar  (N_trj=int(self.tb_traj.text),   length=int(self.tb_days.text))
        
        # Require the text to be numbers
        except ValueError:
            print("You must write a number in the box")
            return

        # Days must be >1
        if trj.length < 2:
            print("Days must be at least 2")
            return
        
        # The values are fine: store them
        self.ret, self.trj = ret, trj

        # Lay the time range and simulate the trajectories
        t = np.arange(self.trj.length)
        paths = self.model(self.trj, self.ret, s_0=self.value_0, seed=self.seed).data

        # Clear the old drawing
        self.ax.clear()

        # Draw the trajectories
        self.ax.plot(t, paths.T, color="steelblue", linewidth=0.8, alpha=0.2)

        # Write a title with the current parameters
        self.ax.set_title(f"{self.trj.N_trj} trajectories of {self.trj.length} days (mean {self.ret.means[0,0]:.2f}, stdev {self.ret.stdevs[0,0]:.2f})")

        # Draw a grid underneath
        self.ax.grid(True, alpha=0.15)

        # Reprise controls
        self.fig.canvas.draw_idle()

    # Changes the seed and redraws (button passes the click event, not needed)
    def new_seed(self, _) -> None:

        # Next seed
        self.seed += 1
        
        # Redraw with the new random numbers
        self.redraw()

    # Saves the shown picture (button passes the click event, not needed)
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
        self.fig.savefig(ROOT / "pictures" / filename, dpi=300, bbox_inches="tight")

        # Show the widgets again
        for ax in l:
            ax.set_visible(True)

        # Reprise controls
        self.fig.canvas.draw_idle()

    # Starts the event loop and returns when the window is closed
    def show(self) -> None:

        # Shows the window and waits for the user 
        plt.show()
