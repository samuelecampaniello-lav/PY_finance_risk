"""
HISTORICAL VALUE AT RISK AND EXPECTED SHORTFALL
Simulates a market, extrapolates returns, calculates VaR and ES.
The results are shown in histograms, with lines indicating losses.

Run from root with:  make run PROG=02_VaR_and_ES
"""
import mylib as SC

def main() -> None:
    
    # Assign values to variables
    tp = SC.TrjPar(N_trj=1,  length=2000*SC.DAYS_PER_YEAR)
    gp = SC.GaussPar(means= 0.1, stdevs=0.25) 
    capital, confidence = 100000, 95
    filename = "VaR_and_ES"

    # Simulate the asset
    market = SC.Portfolio.from_generator(tp, "gbm", gp)

    # Calculate historic VaR and ES
    var = market.historic_VaR(confidence, capital)[0,0]
    es  = market.historic_ES (confidence, capital)[0,0]

    # Plot the histograms
    fig1, ax1 = SC.hist_plot(capital*market.returns.data)

    # Vertical line for VaR
    ax1.axvline(-var, color='red', linestyle='-', linewidth=2, label=f'VaR {confidence}%: {var:.3f}')
    
    # Vertical line for ES
    ax1.axvline(-es, color='red', linestyle='--', linewidth=1, label=f'ES {confidence}%: {es:.3f}')

    # Show the legend (labels given above)
    ax1.legend()
    
    # Set the title
    ax1.set_title("Return distribution with VaR and ES")

    # Save and close the plot
    SC.save_plot(fig1, SC.ROOT / "pictures", filename)


# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()
