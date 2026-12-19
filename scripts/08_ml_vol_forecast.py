"""
MACHINE LEARNING: VOLATILITY FORECAST
Reads the S&P500 prices (first column of the file from 05_yahoo_download),
builds features from the past returns, and tries to forecast the volatility
of the next 5 days. Ridge and random forest are compared with two baselines:
the 21-day historical volatility and the EWMA (lambda=0.94).
The test set is the most recent 25% of the data.

Run from root with:  make run PROG=08_ml_vol_forecast
"""
import matplotlib.pyplot as plt
import mylib as SC
from mylib.ml.features   import vol_dataset, feature_names
from mylib.ml.evaluation import time_split, rmse
from mylib.ml.models     import make_models


def main() -> None:

    # Assign values to variables
    horizon  = 5
    filename = "indices_2001_2026"

    # Read the prices and take the returns of the first asset (S&P500)
    real = SC.Portfolio.from_file("input", filename)
    returns = real.returns.data[0]

    # Build the table of inputs X and the target y
    X, y = vol_dataset(returns, horizon=horizon)
    names = feature_names()

    # Past -> train, future -> test, with a gap as long as the horizon
    X_tr, X_te, y_tr, y_te = time_split(X, y, test_fraction=0.25, gap=horizon)

    # The baselines are just two columns of X: no training needed
    results = {
        "baseline: std 21 days": rmse(y_te, X_te[:, names.index("std_21")]),
        "baseline: EWMA 0.94":   rmse(y_te, X_te[:, names.index("ewma_94")]),
    }

    # Fit each model on the past and test it on the future
    forecasts = {}
    for name, model in make_models().items():
        model.fit(X_tr, y_tr)
        forecasts[name] = model.predict(X_te)
        results[name] = rmse(y_te, forecasts[name])

    # Print the errors (lower is better), daily-volatility units
    for name, err in sorted(results.items(), key=lambda kv: kv[1]):
        print(f"{name:25s} RMSE = {err:.5f}")

    # Plot realized volatility and forecasts on the test period
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(y_te, color="black", lw=1, label="realized (next 5 days)")
    ax.plot(X_te[:, names.index("ewma_94")], lw=1, label="EWMA 0.94")
    ax.plot(forecasts["random_forest"], lw=1, label="random forest")
    ax.set_xlabel("test days")
    ax.set_ylabel("daily volatility")
    ax.legend()
    SC.save_plot(fig, SC.ROOT / "pictures", "ML_vol_forecast")


# These lines ensure the main function, as defined above, is run when the program is called
if __name__ == "__main__":
    main()
