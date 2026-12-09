"""
MIXINS

That is, sets of methods potentially useful when later given to classes.
Like build-a-bear. So cool.
"""
import numpy as np
import scipy as sp

import pandas as pd
from pathlib import Path
from .SC_global import INPUT_DATA, OUTPUT_DATA, TEMP_DATA

# For calculating various measures of risk for assets and portfolios
class RiskMeasures:

    # Calculates the VaR from historical returns
    def historic_VaR(self, clvl:float, capital:float|None=1) -> np.ndarray:

        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
    
        # Select the quantile (uses safety margin percentages)
        loss= -np.quantile(self.returns, 1-clvl/100, axis=-1)
        
        # Return the value at risk
        return loss*capital
    
    # Calculates the ES from historical returns
    def historic_ES (self, clvl:float, capital:float|None=1) -> np.ndarray:
        
        # Check if the threshold is acceptable
        if not 0<= clvl <= 100:
            raise ValueError(f"Confidence must be between 0 and 100, got {clvl}")
    
        # Order the returns horizontally
        ordered = np.sort(self.returns, axis=-1)
    
        # Pick how many to average (fix for python numbers)
        n = max(1, int(np.ceil((1 - clvl/100) * self.trj_par.length - 1e-9)))
    
        # Return the expected shortfall
        return -ordered[:, :n].mean(axis=-1)*capital
    
    # Calcualtes the VaR from return parameters
    def parametric_VaR (self, clvl:float, capital:float|None=1) -> np.ndarray:
    
        # Calculate Z value
        z = sp.norm.ppf(clvl/100)
    
        # Return the VaR
        return capital*(z*self.ret_par.stdevs - self.ret_par.means)
    
    # Calculates the ES from return parameters
    def parametric_ES (self, clvl:float, capital:float|None=1) -> np.ndarray:
    
        # Calculate Z value
        z = sp.norm.ppf(clvl/100)
    
        # Calculate the gaussian in Z
        phi = sp.norm.pdf(z)
    
        # Return the ES
        return capital*( self.ret_par.stdevs*phi/(1-clvl/100) -self.ret_par.means)

