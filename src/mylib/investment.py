"""
INVESTMENT

Takes a Portfolio (a number of assets over time) and invests in it following a strategy.
Every strategy returns a Portfolio with a single series: the value of the investment over time.
"""
# This line allows us to write -> Portfolio even if we're in the process of defining it
# It's treated as a str until later on
# See the other possible approach used in the Returns class
from __future__ import annotations

import numpy                as     np
from   mylib.config         import S_0
from   mylib.mixins.tseries import Returns, Volatility
from   mylib.portfolio      import Portfolio


# Class for investing in the assets of a Portfolio
class Investment:

    # Initialization from which market, distribution weights of capital, tot capital
    def __init__ (self, market:Portfolio, weights:np.ndarray|None=None, capital:float=S_0):

        # Trajectory parameters
        self.trj = market.trj

        # Fractions of the capital if given, or else equal weights
        if weights is None:
            weights = np.full((self.trj.N_trj,1), 100/self.trj.N_trj)
        weights = np.asarray(weights, dtype=float).reshape(-1,1)

        # Check for well defined weight vector
        if weights.shape[0] != self.trj.N_trj:
            raise ValueError(f"Need {self.trj.N_trj} weights, one per asset, got {weights.shape[0]}")
        if not np.isclose(weights.sum(), 100):
            raise ValueError(f"Weights must sum to 100%, got {weights.sum()}")

        # The capital must be a positive amount
        if capital <= 0:
            raise ValueError(f"Capital must be positive, got {capital}")

        # Store the parameters
        self.market  = market
        self.weights = weights
        self.capital = capital


    # Checks if a parameter is a natural number
    @staticmethod
    def check_natural (value:int, name:str):

        if not (isinstance(value, (int, np.integer)) and value >= 1):
            raise ValueError(f"{name} must be a positive integer, got {value!r}")
    
    # Common engine of all strategies, following the money held in each asset step by step
    def strategy_run (self, contribution:float=0.0, contribution_every:int|None=None, rebalance_every:int|None=None) -> Portfolio:

        # Growth factors of the assets: M x (N-1)
        growth = 1 + self.market.returns.data

        # Money held in each asset at the start
        hold = self.capital*self.weights/100

        # Value of the investment and its time-weighted returns
        value = np.empty(self.trj.length)
        value[0] = self.capital
        investment_ret = np.empty(self.trj.length-1)

        # Start going through time day by day
        for t in range(1, self.trj.length):

            # The prices move, the investment grows / shrinks
            hold = hold*growth[:, [t-1]]
            investment_ret[t-1] = hold.sum()/value[t-1] - 1

            # Investor adds money according to weights
            if contribution_every is not None and t % contribution_every == 0:
                hold = hold + self.weights*contribution/100

            # Rebalancings bring back the investments to desired weights
            if rebalance_every is not None and t % rebalance_every == 0:
                hold = self.weights*hold.sum()/100

            # Save the value of the portfolio
            value[t] = hold.sum()

        # The result is a Portfolio with only one time series
        result = Portfolio(value[None, :], dt=self.market.trj.step)

        # Replace the returns with the time-weighted ones (deposits are not returns)
        result.returns = Returns(investment_ret[None, :])

        # Calculate the consequent volatility of the strategy
        result.volatility = Volatility.from_returns(result.returns)

        return result    
    
    # Buy at the start according to the weights and never trade again (weights drift with prices)
    def buy_and_hold (self) -> Portfolio:

        # Run the strategy
        return self.strategy_run()

    # Every "every" steps bring the weights back to the chosen ones
    def rebalance (self, every:int=1) -> Portfolio:

        # Check frequency is acceptable
        self.check_natural(every, "every")

        # Run the strategy
        return self.strategy_run(rebalance_every=every)

    # Every "every" steps invests "amount" of money according to the weights. Allows rebalancing.
    def accumulation_DCA (self, amount:float, every:int=21, rebalance_every:int|None=None) -> Portfolio:

        # Check accumulation and rebalancing frequencies are acceptable
        self.check_natural(every, "every")
        if rebalance_every is not None:
            self.check_natural(rebalance_every, "rebalance_every")

        # Run the strategy
        return self.strategy_run(contribution=amount, contribution_every=every, rebalance_every=rebalance_every)

