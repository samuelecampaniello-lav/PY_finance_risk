"""
MARKET GENERATION

Mixin for generating a Portfolio from random numbers.
It never imports Portfolio: every generator returns cls(...), i.e. the class using the mixin.
REQUIRES: the class using it must be initializable as cls(data, dt=...)
"""

import numpy as np
from mylib.config import S_0, SEED
from mylib.params import TrjPar, GaussPar
from mylib.tools.steps import gauss_steps, fat_tailed_steps


class MarketGeneration:

    # Parameters of the single steps, given the ones of the whole motion
    @staticmethod
    def _step_par(tp:TrjPar, gp:GaussPar) -> tuple[TrjPar, GaussPar]:

        tp_s = TrjPar(N_trj= tp.N_trj, length= tp.length-1, dt_y= tp.step)
        gp_s = GaussPar(means= gp.means*tp_s.step, stdevs= gp.stdevs*np.sqrt(tp_s.step))
        return tp_s, gp_s

    # M arithmetic brownian motions (as plain matrix), with N points (N-1 steps) of length dt
    @classmethod
    def _abm_data(cls, tp:TrjPar, gp:GaussPar, s_0:float, seed:int|None) -> np.ndarray:

        # Calculate the parameters for the steps
        tp_s, gp_s = cls._step_par(tp, gp)

        # Generate M sets of N-1 normally distributed steps
        steps = gauss_steps(tp_s, gp_s, seed=seed)
        
        # Create M starting points at S_0
        start = np.full((tp_s.N_trj,1), s_0)

        # Calculate cumulative motions
        motion = s_0 + np.cumsum(steps, axis=-1)

        # Return overall motions
        return np.hstack((start, motion))

    # Simulates M arithmetic brownian motions, with N points (N-1 steps) of length dt
    @classmethod
    def abm(cls, tp:TrjPar, gp:GaussPar, s_0:float|None=S_0, seed:int|None=SEED):

        return cls(cls._abm_data(tp, gp, s_0, seed), dt=tp.step)

    # Simulates M geometric brownian motions, with N points (N-1 steps) of length dt
    @classmethod
    def gbm(cls, tp:TrjPar, gp:GaussPar, s_0:float|None=S_0, seed:int|None=SEED):
        
        # Calculate the parameters for the abm
        gp_a = GaussPar(means= gp.means - 0.5*(gp.stdevs**2), stdevs= gp.stdevs)
        
        # Generate M arithmetic brownian motions of length N (the log-paths)
        log_path = cls._abm_data(tp, gp_a, 0, seed)
        
        # Derive geometric motion by exponentiating
        return cls(s_0 * np.exp(log_path), dt=tp.step)

    # Simulates M t-student geometric brownian motions, with N points (N-1 steps) of length dt
    @classmethod
    def fat_tailed_gbm(cls, tp:TrjPar, gp:GaussPar, s_0:float|None=S_0, seed:int|None=SEED):

        # Calculate the parameters for the steps
        tp_s, gp_s = cls._step_par(tp, gp)
        
        # Generate M sets of N-1 t-student distributed returns
        ret = fat_tailed_steps(tp_s, gp_s, seed)
        
        # Derive daily multiplication factors (1+R)
        fact = np.hstack((np.ones((tp_s.N_trj, 1)), 1 + ret))

        # Path given by horizontally multiplied factors
        return cls(s_0*np.cumprod(fact, axis=-1), dt=tp.step)
