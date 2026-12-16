"""
GENERATOR OF REALISTIC DATA
Reads data from 25y of SP500, Vanguard Tot Bond Market, Gold Futures COMEX.
Then, generates data with the same correlation matrix.
Lastly, makes a 60-20-20 investment portfolio and prints it.

Run from root with:  make run PROG=06_realistic_generator
"""
import mylib as SC


def main() -> None:
    
    # Read data file through a Portfolio
    real = SC.Portfolio.from_file("input", "indices_2001_2026")

    # Normalize the data and create a corresponding Portfolio
    normdata = real.data / real.data[:, :1] * SC.S_0
    norm = SC.Portfolio(normdata)

    # Print the real portfolio trajectories
    norm.trj_plot(folder=SC.ROOT / "pictures", filename="real_data")

    # Save their returns and correlation of returns matrix
    corr =  norm.returns.corrl()
    gp_real = SC.GaussPar(norm.ann_rtrns(), norm.ann_stdvs())

    # Generate Portfolio with the correlation measured
    simul = SC.Portfolio.from_generator(real.trj, "fat_tailed_gbm", gp_real, corr)

    # Print the simulated portfolio trajectories
    simul.trj_plot(folder=SC.ROOT / "pictures", filename="simul_data")

    # Makes an investment on the simulated portfolio
    money = SC.Investment(simul, [60, 20, 20]).buy_and_hold()

    # Prints the results
    money.trj_plot(folder=SC.ROOT / "pictures", filename="60_20_20")

    # Print the Sharpe ratio to terminal
    print(f"Sharpe ratio: {money.sharpe()}")

# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()




