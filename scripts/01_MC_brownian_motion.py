"""
MONTE CARLO - BROWNIAN MOTIONS
Simulates a gdifferent types of brownian motion, 
then makes graphs of the trajectories

Run from root with:  make run PROG=01_MC_brownian_motion
"""
import numpy as np
import mylib as SC

def main() -> None:
    
    # Assign values to variables
    tp = SC.TrjPar(N_trj=10,  length=1*SC.DAYS_PER_YEAR)
    gp = SC.GaussPar(means= 0.1, stdevs=0.15) 
    ep = SC.EwmaPar(gauss_par_0=gp, decay=0.94)

    # Create a ficticious correlation matrix
    if tp.N_trj == 3:    
        correlation = np.array([
        [ 1.0,  0.8, -0.3],
        [ 0.8,  1.0, -0.2],
        [-0.3, -0.2,  1.0]
        ])
    else: 
        correlation = None

    # Simulate the brownian motions
    results_abm   = SC.Portfolio.from_generator(tp, "abm", parameters=gp, corr=correlation)
    results_gbm   = SC.Portfolio.from_generator(tp, "gbm", parameters=gp, corr=correlation)
    results_ftgbm = SC.Portfolio.from_generator(tp, "fat_tailed_gbm", parameters=gp, corr=correlation)
    results_ewma  = SC.Portfolio.from_generator(tp, "ewma", parameters=ep, corr=correlation)

    # Print the results on graphs
    results_abm.trj_plot(folder=SC.ROOT/"pictures", filename="Arithmetic")
    results_gbm.trj_plot(folder=SC.ROOT/"pictures", filename="Geometric")
    results_ftgbm.trj_plot(folder=SC.ROOT/"pictures", filename="Fat_tails")
    results_ewma.trj_plot(folder=SC.ROOT/"pictures", filename="EWMA_volatility")


# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()
