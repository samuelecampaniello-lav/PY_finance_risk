"""
INTERACTIVE TRAJECTORIES

Wip

Run from root with: make run PROG=04_interactive_trj
"""
import mylib as SC
import matplotlib.pyplot as plt

def main():
    app = SC.Controller(SC.RiskModel(), SC.RiskView())
    plt.show()

# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()