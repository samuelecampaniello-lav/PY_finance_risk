""" TESTS FOR SC_FINANCE """

import numpy as np
import pytest
from mylib import returns, log_returns, historic_VaR, historic_ES

# USEFUL -------------------------

# One trajectory with returns -0.01, -0.02, ..., -1.00 (100 values).
def worst_case_row() -> np.ndarray:
    return -np.arange(1, 101, dtype=float)[None, :] / 100


# RETURNS -------------------------

def test_returns_directcalculation():
    
    # Hand picked prices
    prices = np.array([[100.0, 110.0, 121.0]])

    # Returns should be exactly 10%
    assert returns(prices) == pytest.approx(np.array([[0.1, 0.1]]))

def test_returns_shape():

    # Hand picked sizes of matrix
    prices = np.ones((3, 5))

    # Returns should be have length-1
    assert returns(prices).shape == (3, 4)

def test_returns_lineindependence():

    # Hand picked prices
    prices = np.array([[100.0, 110.0, 121.0],
                       [50.0, 25.0, 50.0]])
    
    # Expected returns shouldn't speak through lines
    expected = np.array([[0.1, 0.1],
                         [-0.5, 1.0]])
    assert returns(prices) == pytest.approx(expected)

def test_returns_nochange():

    # Chosen constant prices
    prices = np.full((2, 6), 42.0)

    # Returns should be zero
    assert returns(prices) == pytest.approx(np.zeros((2, 5)))

def test_returns_backtoprices():

    # Given random prices
    rng = np.random.default_rng(0)
    prices = 100 * np.cumprod(1 + rng.normal(0, 0.01, (4, 50)), axis=1)
    
    # You should be able to obtain them back from returns
    rebuilt = prices[:, :1] * np.cumprod(1 + returns(prices), axis=1)
    assert rebuilt == pytest.approx(prices[:, 1:])


# LOG_RETURNS -------------------------

def test_log_returns_directcalculation ():
    
    # Hand picked prices
    prices = np.array([[100.0, 110.0, 121.0]])
    
    # Returns should be exactly log(1 + 10%)
    assert log_returns(prices) == pytest.approx(np.log(1.1) * np.ones((1, 2)))

def test_log_returns_shape():
    
    # Hand picked sizes of matrix
        prices = np.ones((3, 5))
    
        # Returns should be have length-1
        assert log_returns(prices).shape == (3, 4)

def test_log_returns_andsimplereturns():
    
    # Given random prices
    rng = np.random.default_rng(1)
    prices = 100 * np.cumprod(1 + rng.normal(0, 0.01, (3, 40)), axis=1)
    
    # You should be able to calculate one return from the other
    assert log_returns(prices) == pytest.approx(np.log1p(returns(prices)))

def test_log_returns_sunwithtime():

    # Given random prices
    rng = np.random.default_rng(2)
    prices = 100 * np.cumprod(1 + rng.normal(0, 0.01, (3, 40)), axis=1)
    
    # Summing all of them
    total = log_returns(prices).sum(axis=1)
    
    # Should be like calculating start-end log return
    assert total == pytest.approx(np.log(prices[:, -1] / prices[:, 0]))


# HISTORIC_VAR -------------------------

def test_historic_VaR_directcalculation():
    
    # 5% quantile of -1.00..-0.01 (100 values) should be -0.9505 (lin. interpolation)
    assert historic_VaR(worst_case_row(), 1000, 95) == pytest.approx([950.5])

def test_historic_VaR_proportionaltocapital():
    
    # Given same returns, VaR should go linearly with capital
    r = worst_case_row()
    assert historic_VaR(r, 2000, 95) == pytest.approx(2 * historic_VaR(r, 1000, 95))

def test_historic_VaR_lineindependence():

    # Stacking lines vertically
    r = np.vstack([worst_case_row()[0], 2 * worst_case_row()[0], 0.5 * worst_case_row()[0]])
    var = historic_VaR(r, 1000, 95)
    
    # Shouldn't affect VaR shape or results
    assert var.shape == (3,)
    assert var == pytest.approx(var[0] * np.array([1.0, 2.0, 0.5]))

def test_historic_VaR_growswithconfidence():
    
    # Given random prices (e.g. normal distr)
    rng = np.random.default_rng(3)
    r = rng.normal(0, 0.01, (2, 10_000))

    # Should leave VaR growing with confidence level
    assert np.all(historic_VaR(r, 1, 99) >= historic_VaR(r, 1, 95))

# Sets the invalid values of the variable to be tested
@pytest.mark.parametrize("clvl", [-1, 100.1, 101, 250])
def test_historic_VaR_invalidconfidencelvl(clvl):

    # Uses a function in a safe space expecting an error
    with pytest.raises(ValueError):
        historic_VaR(worst_case_row(), 1000, clvl)


# HISTORIC_ES -------------------------

def test_historic_ES_directcalculation():
    
    # 95%: the 5 worst returns are -1.00..-0.96 -> mean -0.98
    # without the 1e-9 safety margin, 6 values would be used: 0.975
    assert historic_ES(worst_case_row(), 1000, 95) == pytest.approx([980.0])

def test_historic_ES_limitcase():
    
    # 99% with only 100 values: the tail should be the single worst return
    assert historic_ES(worst_case_row(), 1000, 99) == pytest.approx([1000.0])

def test_historic_ES_proportionaltocapital():

    # Given same returns, VaR should go linearly with capital
    r = worst_case_row()
    assert historic_ES(r, 2000, 95) == pytest.approx(2 * historic_ES(r, 1000, 95))

def test_historic_ES_lineindependence():
    
    # Stacking lines vertically
    r = np.vstack([worst_case_row()[0], 2 * worst_case_row()[0]])
    es = historic_ES(r, 1000, 95)
    
    # Shouldn't affect VaR shape or results
    assert es.shape == (2,)
    assert es == pytest.approx([980.0, 1960.0])

def test_historic_ES_largerthanVaR():

    # Given random prices (e.g. normal dist)
    rng = np.random.default_rng(5)
    r = rng.normal(0, 0.01, (3, 10_000))

    # ES should always be larger than VaR
    assert np.all(historic_ES(r, 1000, 99) >= historic_VaR(r, 1000, 99))

# Sets the invalid values of the variable to be tested
@pytest.mark.parametrize("clvl", [-1, 100.1, 101, 250])
def test_historic_ES_invalidconfidencelvl(clvl):
    
    # Uses a function in a safe space expecting an error
    with pytest.raises(ValueError):
        historic_ES(worst_case_row(), 1000, clvl)
