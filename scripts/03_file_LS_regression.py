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
    value_0, mean_y, stdev_y, dt, days= 100.0, 0.07, 0.15, 1/SC.DAYS_PER_YEAR, 20*SC.DAYS_PER_YEAR
    N_trajectories = 1
    seed = 273
    filename = "Cache_for_fit"

    # Generate the market 
    mkt = SC.fat_tailed_gbm(value_0, mean_y, stdev_y, dt, days, N_trajectories, seed)

    # Write the data in a .csv file
    SC.write_CSV( mkt, filename, "temp")

    # Read back the data itself
    data = SC.read_CSV(filename, "temp")

    # Deletes the now used temporary data file
    SC.delete_data(filename + ".csv", "temp")

    # Write a vector of natural numbers (x=time in the fit)
    time = np.arange(days-1)

    # Calculate returns, makes it a vector (y=returns in the fit)
    ret = SC.returns(data)[0]

    # Make the linear regression
    res = SC.linear_fit(time, ret)

    # Plot the points
    fig, ax = SC.scatter_plot(time, ret)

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


