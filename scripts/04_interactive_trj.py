"""
INTERACTIVE TRAJECTORIES

Allows to draw randomly generated trajectories with dinamically chosen parameters
and an interactive interface to write them.

Run from root with: make run PROG=04_interactive_trj
"""
import mylib as SC
import matplotlib.pyplot as plt

def main():
    
    SC.VisualizerController(SC.TrajectoriesModel(), SC.TrajectoriesView())
    plt.show()

# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()