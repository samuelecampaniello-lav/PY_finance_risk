"""
INTERACTIVE TRAJECTORIES

Wip

Run from root with: make run PROG=04_interactive_trj
"""
import mylib as SC


def main() -> None:

    # Create the application object
    app = SC.InteractiveTrj(SC.Portfolio.fat_tailed_gbm)

    # Start the app (loop until closed)
    app.show()


# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()