"""
INTERACTIVE TRAJECTORIES

Wip

Run from root with: make run PROG=04_interactive_trj
"""
import mylib as SC


def main() -> None:

    # Create the application object
    app = SC.InteractiveTrj(SC.fat_tailed_gbm)

    # Start the app (loop until closed)
    app.show()


# Run main() only when the file is launched, not when it is imported
if __name__ == "__main__":
    # Start the program
    main()