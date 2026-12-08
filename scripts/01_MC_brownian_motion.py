"""
MONTE CARLO - BROWNIAN MOTIONS
Simulates a given number of arithmetic and geometric brownian motion, 
then makes graphs of the trajectories

Run from root with:  make run PROG=01_MC_brownian_motion
"""
import mylib as SC

def main() -> None:
    # Assign values to variables
    tp = SC.TrjPar(N_trj=200,  length=20*SC.DAYS_PER_YEAR)
    rp = SC.RetPar(means= 0.1, stdevs=0.25) 
    
    # I want to generate M trajectories with  m=0.1, s=0.25 
    # Is the only way to do it making a ndarray of size (M,1)?
    # Can't I have some function / initialization to do it?

    # Simulate the 2 brownian motions
    results_abm = SC.abm(value_0, mean_y, stdev_y, dt, days, N_trajectories)
    results_gbm = SC.gbm(value_0, mean_y, stdev_y, dt, days, N_trajectories)

    # Print the results on graphs
    SC.trj_plot(results_abm, dt, folder=SC.ROOT/"pictures", filename="Arithmetic")
    SC.trj_plot(results_gbm, dt, folder=SC.ROOT/"pictures", filename="Geometric")


# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()
