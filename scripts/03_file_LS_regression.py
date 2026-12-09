"""
LEAST SQUARE REGRESSION FROM FILES
Simulates a market with fat tails, writes data in a file,
then reads them to make a least square regression and find the mean return.

Run from root with:  make run PROG=03_file_LS_regression
"""
import matplotlib.patches as mpatches
import numpy as np
import mylib as SC

def main() -> None:

    # Assign values to variables
    tp = SC.TrjPar(N_trj=1,  length=2*SC.DAYS_PER_YEAR)
    rp = SC.RetPar(means= 0.1, stdevs=0.25) 
    capital, confidence = 100000, 95
    filename = "Cache_for_fit"

    # Generate the market 
    mkt0 = SC.Asset( SC.fat_tailed_gbm(tp, rp) )

    # Write the data in a .csv file
    mkt0.write_CSV("temp", filename)

    # Read back the data itself
    mkt1 = SC.Asset(folder="temp", filename=filename)

    # Delete the now used temporary data file
    SC.delete_data("temp", filename + ".csv")

    # Write a vector of natural numbers (x=time)
    time = np.arange(mkt1.trj_par.length-1)

    # Make the linear regression (y=returns, must be a vector)
    res = SC.linear_fit(time, mkt1.returns[0])

    # Plot the points
    fig, ax = SC.scatter_plot(time, mkt1.returns[0])

    # Plot the regressed line
    SC.line_plot(res.slope, res.intercept, ax)

    # Add the legend containing R^2 and p-value
    leg = mpatches.Patch(color='red', label=SC.linear_fit_label(res))
    ax.legend(handles=[leg])

    # Save and close the plot
    SC.save_plot(fig, SC.ROOT / "pictures", "Linear_fit")


# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()


