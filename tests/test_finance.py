""" TESTS FOR FINANCE """

import numpy as np
import pytest
from mylib import Portfolio, Investment

# USEFUL -------------------------

# One asset whose daily returns are exactly the given ones (prices start at 100).
def portfolio_from_returns(rets: np.ndarray) -> Portfolio:
    start  = np.ones((rets.shape[0], 1))
    prices = 100 * np.cumprod(np.hstack((start, 1 + rets)), axis=-1)
    return Portfolio(prices)


# RISK -------------------------

def test_max_drawdown_directcalculation():

    # Hand picked prices: peak at 120, bottom at 60
    market = Portfolio(np.array([[100.0, 120.0, 60.0, 90.0]]))

    # The worst fall from a peak is 60/120 - 1 = -50%
    assert market.max_drawdown() == pytest.approx(np.array([[-50.0]]))

def test_historic_VaR_ES_directcalculation():

    # Hand picked returns: -0.1%, -0.2%, ..., -10% (100 values)
    market = portfolio_from_returns(-np.arange(1, 101)[None, :] / 1000)

    # The 95% tail is made of the 5 worst returns: -10.0%, ..., -9.6%
    # VaR is the end of the tail, ES is its average
    assert market.historic_VaR(95) == pytest.approx(np.array([[0.096]]))
    assert market.historic_ES(95)  == pytest.approx(np.array([[0.098]]))

def test_parametric_VaR_ES_directcalculation():

    # Hand picked returns: mean 0.01, unbiased stdev 0.01*sqrt(4/3)
    market = portfolio_from_returns(np.array([[0.0, 0.02, 0.0, 0.02]]))
    stdev  = 0.01 * np.sqrt(4/3)

    # At 95% the gaussian tables give VaR = 1.6449 stdevs and ES = 2.0627 stdevs, minus the mean
    assert market.parametric_VaR(95) == pytest.approx(np.array([[1.6449 * stdev - 0.01]]), rel=1e-4)
    assert market.parametric_ES (95) == pytest.approx(np.array([[2.0627 * stdev - 0.01]]), rel=1e-4)


# INVESTMENT -------------------------

def test_buy_and_hold_directcalculation():

    # Hand picked prices: one asset doubles, the other halves
    market = Portfolio(np.array([[100.0, 200.0],
                                 [100.0,  50.0]]))

    # Half of 1000 in each: 500*2 + 500*0.5 = 1250
    result = Investment(market, capital=1000).buy_and_hold()
    assert result.data[0, -1] == pytest.approx(1250.0)

def test_accumulation_DCA_nodeposits_asreturns():

    # Constant prices: the market never moves
    market = Portfolio(np.full((2, 50), 100.0))

    # Deposits of 100 at steps 10, 20, 30, 40: the final value is 1000 + 4*100
    result = Investment(market, capital=1000).accumulation_DCA(amount=100, every=10)
    assert result.data[0, -1] == pytest.approx(1400.0)

    # Deposits are not returns: the investment must have earned exactly zero
    assert result.ann_rtrns() == pytest.approx(np.array([[0.0]]))
