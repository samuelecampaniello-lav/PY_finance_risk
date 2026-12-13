"""
RISK MANAGEMENT

The heart of the whole PY_finance_risk project.
Mixins for calculating various risk management metrics.
"""
import numpy                as     np
from   scipy.stats          import norm
from   typing               import TYPE_CHECKING
from   mylib.params         import TrjPar
from   mylib.mixins.tseries import Returns

# Mixin for quantifying the risk of a Portfolio
# After the name, annotations allow the use of undefine variable types
class RiskMeasures:
    data:    np.ndarray
    trj:     TrjPar
    returns: Returns

    # These lines protect the use of functions defined in external mixins
    # This way we remove the need for superfluous matrioska-like mixins
    if TYPE_CHECKING:
        def ann_rtrns(self) -> np.ndarray: ...
        def ann_stdvs(self) -> np.ndarray: ...
    
    # Checks that the confidence level is a percentage
    @staticmethod
    def check_clvl(clvl:float):

        if not 50 <= clvl < 100:
            raise ValueError(f"Meaningful confidence must be between 50 and 100, got {clvl}")

    # Given M vectors of N numbers, returns the max drawdown [%]
    def max_drawdown(self) -> np.ndarray:

        # Prepare the starting position
        start = np.ones((self.trj.N_trj, 1))

        # Build the cumulative return
        wealth = np.cumprod(np.hstack((start, 1 + self.returns.data)), axis=-1)
        
        # Identify the peak (so that deposits are ignored)
        peak = np.maximum.accumulate(wealth, axis=-1)
        
        # Return the pax drawdown as a percentage
        return np.min(100*(wealth/peak - 1), axis=-1, keepdims=True)

    # Given M vectors of N numbers, returns the leftmost percentile dataset
    def left_tail(self, clvl):

        # Check that the confidence is well defined
        self.check_clvl(clvl)

        # Reorder the data smallest to largest horizontally
        ordered = np.sort(self.returns.data, axis=-1)
        
        # Select the percentile datapoint
        n = max(1, int(np.ceil((1 - clvl/100) * ordered.shape[-1] - 1e-9)))
        
        # Return the datasets of interest
        return ordered[..., :n]

    # Calculares the VaR from historical data
    def historic_VaR(self, clvl, capital=1):

        # Rightmost point of the loss tail
        return -self.left_tail(clvl)[..., -1:] * capital

    # Calculates the ES from historical data
    def historic_ES(self, clvl, capital=1):
        
        # Average point of the loss tail
        return -self.left_tail(clvl).mean(axis=-1, keepdims=True) * capital

    # Calculates the VaR from gaussian return parameters
    def parametric_VaR (self, clvl:float, capital:float=1) -> np.ndarray:

        # Check if the threshold is acceptable
        self.check_clvl(clvl)
            
        # Calculate Z value
        z = norm.ppf(clvl/100)
    
        # Return the VaR
        return capital*(z*self.returns.stdvs() - self.returns.means())
    
    # Calculates the ES from gaussian return parameters
    def parametric_ES  (self, clvl:float, capital:float=1) -> np.ndarray:

        # Check if the threshold is acceptable
        self.check_clvl(clvl)
        
        # Calculate Z value
        z = norm.ppf(clvl/100)
    
        # Calculate the gaussian in Z
        phi = norm.pdf(z)
    
        # Return the ES
        return capital*( self.returns.stdvs()*phi/(1-clvl/100) - self.returns.means())

        # Fraction of days in which the loss exceeded the VaR (should be close to 1 - clvl/100)
    
    # Counts the percentage of days with losses greater than VaR
    def exceptions_VaR(self, clvl:float, model:str="parametric") -> np.ndarray:
    
        # Pick the VaR to be tested (as return threshold, capital = 1)
        if model == "parametric":
            var = self.parametric_VaR(clvl)
        elif model == "historic":
            var = self.historic_VaR(clvl)
        else:
            raise ValueError(f"Model for the VaR must be parametric or historic, got {model!r}")

        # Losses are returns with changed sign
        losses = -self.returns.data

        # Fraction of days with a loss bigger than the VaR
        return np.mean(losses > var, axis=-1, keepdims=True)

    # Calculates the Sharpe ratio
    def sharpe(self, r_rf:float=0.0) -> np.ndarray:

        # Annualized excess return over the risk-free rate per unit of volatility
        return (self.ann_rtrns() - r_rf) / self.ann_stdvs()


    