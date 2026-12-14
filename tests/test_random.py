""" TESTS FOR RANDOM """

import numpy as np
from mylib import Portfolio, TrjPar, GaussPar

# USEFUL -------------------------

# Three geometric brownian motions with the given seed.
def simulate(seed: int) -> np.ndarray:
    tp = TrjPar(N_trj=3, length=100)
    gp = GaussPar(means=0.1, stdevs=0.2)
    return Portfolio.from_generator(tp, "gbm", gp, seed=seed).data


# GENERATION -------------------------

def test_generator_seedreproducibility():

    # The same seed should give exactly the same trajectories
    assert np.array_equal(simulate(1), simulate(1))

    # A different seed should give different ones
    assert not np.array_equal(simulate(1), simulate(2))

def test_generator_startvalue():

    # Every trajectory should start from S_0 (default 100)
    assert np.allclose(simulate(1)[:, 0], 100.0)
