"""
MONTE CARLO - BROWNIAN MOTIONS
Simulates a given number of arithmetic and geometric brownian motion,
then makes graphs of the trajectories

Run from root with:  make run PROG=MC_brownian_motion
"""
from pathlib import Path
import mylib as SC
ROOT = Path(__file__).resolve().parent.parent

def main() -> None:
    # Assign values to variables
    value_0, mean_y, stdev_y, dt, days= 100.0, 0.1, 0.25, 1/SC.DAYS_PER_YEAR, 20*SC.DAYS_PER_YEAR
    N_trajectories = 100
    seed = 273

    # Simulate the 2 brownian motions
    results_abm = SC.abm(value_0, mean_y, stdev_y, dt, days, N_trajectories, seed)
    results_gbm = SC.gbm(value_0, mean_y, stdev_y, dt, days, N_trajectories, seed)

    # Print the results on graphs
    SC.traj_plot(results_abm, dt, ROOT / "pictures", "Arithmetic")
    SC.traj_plot(results_gbm, dt, ROOT / "pictures", "Geometric")


# These lines ensure the main function, as defined above, 
# is run when the program is called
if __name__ == "__main__":
    main()
