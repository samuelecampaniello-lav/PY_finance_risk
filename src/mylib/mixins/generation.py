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
from   typing             import TYPE_CHECKING

# Generates various market histories
# REQUIRES: initializable as cls(data, dt=...)
class MarketGeneration:

    # Placeholder for initialization
    # Allows returning cls(...) without mistakes
    if TYPE_CHECKING:
        def __init__(self, data:np.ndarray, dt:float=...)->None: ...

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
        s_0:float=S_0, seed:int=SEED):

        # Correct parameters for single step (N-1 steps)
        tp_s, gp_s = cls.step_par(tp, gp)

        # Build the steps from the parameters
        steps = gauss_steps(tp_s, gp_s, seed=seed)
        
        # Make the starting point
        zeros = np.zeros((tp_s.N_trj, 1))
        
        # Build the complete motion
        motion = s_0 * (1 + np.cumsum(np.hstack((zeros, steps)), axis=-1))

        # Return the Portfolio
        return cls(motion, dt=tp.step)

    # Simulates M geometric brownian motions with N points (N-1 steps of length dt)
    @classmethod
    def gbm(cls, tp:TrjPar, gp:GaussPar, 
        s_0:float=S_0, seed:int=SEED):

        # Calculate the parameters for the steps
        tp_s, gp_s = cls.step_par(tp, gp)

        # Generate M sets of N-1 normally distributed log returns
        logret = gauss_steps(tp_s, GaussPar(gp_s.means - 0.5*gp_s.stdevs**2, gp_s.stdevs), seed)

       # Derive the complete log motion
        path = np.hstack((np.zeros((tp_s.N_trj, 1)), np.cumsum(logret, axis=-1)))
        
        # Calculate path by exponentiating start + steps
        return cls(s_0*np.exp(path), dt=tp.step)

    # Simulates M t-student geometric brownian motions, with N points (N-1 steps of length dt)
    @classmethod
    def fat_tailed_gbm(cls, tp:TrjPar, gp:GaussPar, 
        s_0:float=S_0, seed:int=SEED):

        # Calculate the parameters for the steps
        tp_s, gp_s = cls.step_par(tp, gp)
        
        # Generate M sets of N-1 t-student distributed log returns
        logret = fat_tailed_steps(tp_s, GaussPar(gp_s.means - 0.5*gp_s.stdevs**2, gp_s.stdevs), seed)
        
        # Derive the complete log motion
        path = np.hstack((np.zeros((tp_s.N_trj, 1)), np.cumsum(logret, axis=-1)))

        # Path given by exponentiating
        return cls(s_0*np.exp(path), dt=tp.step)

