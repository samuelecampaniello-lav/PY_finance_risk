"""
INTERACTIVE VAR AND ES

Allows to draw randomly generated trajectories with dinamically chosen parameters
and an interactive interface to write them.

Run from root with: make run PROG=07_interactive_VaR_ES
"""
import mylib as SC
import matplotlib.pyplot as plt

def main():
    
    SC.VisualizerController(SC.RiskModel(), SC.RiskView())
    plt.show()

# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()