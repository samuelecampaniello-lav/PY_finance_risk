"""
FEATURES AND TARGETS FOR MACHINE LEARNING

Turns a vector of returns into a table X (inputs) and a vector y (target).
Must contain pure math on vector data, independent of Portfolio class.

GOLDEN RULE: row t of X may only use returns up to day t included.
The target y of row t lives entirely in the future (days t+1 ... t+horizon).
"""
import numpy        as     np
import pandas       as     pd
from   mylib.config import EWMA_DECAY


# Given number of lags, returns the names of the columns of X for volatility forecast, in order 
def vol_feature_names(n_lags:int = 5) -> list[str]:
    
    # Lags, stdevs and the baseline too are all columns
    return [f"abs_r_lag{k}" for k in range(n_lags)] + ["std_5", "std_21", "ewma_94"]


# Given N returns of 1 asset, builds the table X and the target y for volatility forecasting
# Target y(t) = stdev of the returns of days t+1 ... t+horizon
def vol_dataset(returns:np.ndarray, horizon:int = 5, n_lags:int = 5) -> tuple[np.ndarray, np.ndarray]:

    # Check the input is a single series
    returns = np.asarray(returns, dtype=float)
    if returns.ndim != 1:
        raise ValueError("You need one 1D vector of returns (one asset at a time)")
    
    # Check horizon and lags are well defined
    if horizon < 2 or n_lags < 1:
        raise ValueError("The horizon must be at least 2 and n_lags at least 1")

    # pandas' Series class makes shifting and rolling easier
    r = pd.Series(returns)

    # Input features: past returns, medium-rolling stdev, long-rolling stdev
    feats           = {f"abs_r_lag{k}": r.abs().shift(k) for k in range(n_lags)}
    feats["std_5"]  = r.rolling(5).std()
    feats["std_21"] = r.rolling(21).std()

    # Baseline: EWMA volatility, computed recursively on the squared returns
    feats["ewma_94"]= np.sqrt( (r**2).ewm(alpha=1-EWMA_DECAY, adjust=False).mean() )

    # Target: rolling(h) at day t+h covers days t+1 ... t+h 
    # shift(-h) brings it back to day t
    y = r.rolling(horizon).std().shift(-horizon)

    # Drop the rows where something is NaN (start of the series for the features, end for the target)
    table = pd.DataFrame(feats).assign(target=y).dropna()
    return table.drop(columns="target").to_numpy(), table["target"].to_numpy()
