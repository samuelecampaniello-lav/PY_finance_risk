"""
HISTORICAL VALUE AT RISK AND EXPECTED SHORTFALL
Simulates a market, extrapolates returns, calculates VaR and ES.
The results are shown in histograms, with lines indicating losses.

Run from root with:  make run PROG=VaR_and_ES
"""
import matplotlib.pyplot as plt
from pathlib import Path
import mylib as SC
ROOT = Path(__file__).resolve().parent.parent

def main() -> None:
    # Assign values to variables
    value_0, mean_y, stdev_y, dt, days= 100.0, 0.07, 0.15, 1/SC.DAYS_PER_YEAR, 30*SC.DAYS_PER_YEAR
    capital, confidence = 100000, 95
    N_trajectories = 1
    seed = 273
    filename = "VaR_and_ES"

    # Simulate the market
    market = SC.gbm(value_0, mean_y, stdev_y, dt, days, N_trajectories, seed)

    # Derive the returns
    ret = SC.returns(market)

    # Calculate VaR and ES
    var = SC.historic_VaR(ret, capital, confidence)[0]
    es = SC.historic_ES(ret, capital, confidence)[0]

    # Plot the histograms
    fig1, ax1 = SC.hist_plot(capital*ret)

    # Vertical line for VaR
    ax1.axvline(-var, color='red', linestyle='-', linewidth=2, label=f'VaR {confidence}%: {var:.3f}')
    
    # Vertical line for ES
    ax1.axvline(-es, color='red', linestyle='--', linewidth=1, label=f'ES {confidence}%: {es:.3f}')

    # Show the legend (labels given above)
    ax1.legend()
    
    # Set the title
    ax1.set_title('Return distribution with VaR and ES')

    # Fit to the image size
    fig1.tight_layout()

    # Save in the folder with chosen name
    fig1.savefig(ROOT / "pictures" / (filename+".png"), dpi=300, bbox_inches="tight")
    
    # Close the plot
    plt.close(fig1)


# These lines ensure the main function, as defined above, 
# is run when the program is called
if __name__ == "__main__":
    main()
