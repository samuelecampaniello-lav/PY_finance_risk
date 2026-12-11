"""
RANDOM DATA GENERATION

Mixins for generating random mscenarious with various models.
Reliant of course on tools/random and params/ .
Remember: never import the class, generators returns cls(...) themselves.
"""
import numpy              as     np
from   mylib.config       import S_0, SEED
from   mylib.params       import TrjPar, GaussPar
from   mylib.tools.random import gauss_steps, fat_tailed_steps


# Generates various market histories
# REQUIRES: initializable as cls(data, dt=...)
class MarketGeneration:

    # Given the parameters of the motion (yearly), returns the single step parameters
    @staticmethod
    def step_par(tp:TrjPar, gp:GaussPar) -> tuple[TrjPar, GaussPar]:

        # Steps are one less than points
        tp_s = TrjPar(N_trj= tp.N_trj, length= tp.length-1, dt_y= tp.step)

        # Use sqrt of time rule for gaussian parameters
        gp_s = GaussPar(means= gp.means*tp_s.step, stdevs= gp.stdevs*np.sqrt(tp_s.step))
        
        # Return as a tuple
        return tp_s, gp_s

    # Simulates M arithmetic brownian motions with N points (N-1 steps of length dt)
    @classmethod
    def abm(cls, tp:TrjPar, gp:GaussPar, 
        s_0:float|None=S_0, seed:int|None=SEED):

        # Calculate the parameters for the steps
        tp_s, gp_s = cls.step_par(tp, gp)

        # Generate M sets of N-1 normally distributed steps
        steps = gauss_steps(tp_s, gp_s, seed=seed)
        
        # Create M starting points at S_0
        start = np.full((tp_s.N_trj,1), s_0)

        # Calculate cumulative motions
        motion = s_0 + np.cumsum(steps, axis=-1)

        # Return overall motions
        return cls( np.hstack((start, motion)), dt=tp.step )

    # Simulates M geometric brownian motions with N points (N-1 steps of length dt)
    @classmethod
    def gbm(cls, tp:TrjPar, gp:GaussPar, 
        s_0:float|None=S_0, seed:int|None=SEED):

        # Calculate the parameters for the steps
        tp_s, gp_s = cls.step_par(tp, gp)

        # Generate M sets of N-1 normally distributed log returns
        logret = gauss_steps(tp_s, GaussPar(gp_s.means - 0.5*gp_s.stdevs**2, gp_s.stdevs), seed=seed)

        # Calculate path by exponentiating start + steps
        return cls(s_0*np.exp(np.hstack((np.zeros((tp_s.N_trj,1)), np.cumsum(logret, axis=-1)))), dt=tp.step)

    # Simulates M t-student geometric brownian motions, with N points (N-1 steps of length dt)
    @classmethod
    def fat_tailed_gbm(cls, tp:TrjPar, gp:GaussPar, 
        s_0:float|None=S_0, seed:int|None=SEED):

        # Calculate the parameters for the steps
        tp_s, gp_s = cls.step_par(tp, gp)
        
        # Generate M sets of N-1 t-student distributed returns
        ret = fat_tailed_steps(tp_s, gp_s, seed)
        
        # Derive daily multiplication factors (1+R)
        fact = np.hstack((np.ones((tp_s.N_trj, 1)), 1 + ret))

        # Path given by horizontally multiplied factors
        return cls(s_0*np.cumprod(fact, axis=-1), dt=tp.step)

