"""
RANDOM DATA GENERATION

Mixins for generating random mscenarious with various models.
Reliant of course on tools/random and params/ .
Remember: never import the class, generators returns cls(...) themselves.
"""
import numpy              as     np
from   mylib.config       import S_0, SEED
from   mylib.params       import TrjPar, GaussPar, EwmaPar
from   mylib.tools.random import gauss_steps, fat_tailed_steps, corr_gauss_steps, corr_fat_tailed_steps
from   typing             import TYPE_CHECKING

# Generates various market histories
# REQUIRES: initializable as cls(data, dt=...)
class MarketGeneration:

    # Placeholder for initialization
    # Allows returning cls(...) without mistakes
    if TYPE_CHECKING:
        def __init__(self, data:np.ndarray, dt:float=..., volatility:np.ndarray|None=...): ...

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
    def abm(cls, tp:TrjPar, gp:GaussPar, corr:np.ndarray|None=None,
        s_0:float=S_0, seed:int=SEED):

        # Correct parameters for single step (N-1 steps)
        tp_s, gp_s = cls.step_par(tp, gp)

        # Build the steps from the parameters
        if corr is None:
            steps = gauss_steps(tp_s, gp_s, seed=seed)
        else:
            steps = corr_gauss_steps(tp_s, gp_s, corr, seed=seed)
        
        # Make the starting point
        zeros = np.zeros((tp_s.N_trj, 1))
        
        # Build the complete motion
        motion = s_0 * (1 + np.cumsum(np.hstack((zeros, steps)), axis=-1))

        # Return the Portfolio
        return cls(motion, dt=tp.step, volatility=np.broadcast_to(gp_s.stdevs, steps.shape))

    # Simulates M geometric brownian motions with N points (N-1 steps of length dt)
    @classmethod
    def gbm(cls, tp:TrjPar, gp:GaussPar, corr:np.ndarray|None=None,
        s_0:float=S_0, seed:int=SEED):

        # Calculate the parameters for the steps
        tp_s, gp_s = cls.step_par(tp, gp)

        # Generate M sets of N-1 normally distributed log returns
        if corr is None:
            logret = gauss_steps(tp_s, GaussPar(gp_s.means - 0.5*gp_s.stdevs**2, gp_s.stdevs), seed)
        else:
            logret = corr_gauss_steps(tp_s, GaussPar(gp_s.means - 0.5*gp_s.stdevs**2, gp_s.stdevs), corr, seed)

        # Derive the complete log motion
        path = np.hstack((np.zeros((tp_s.N_trj, 1)), np.cumsum(logret, axis=-1)))
        
        # Calculate path by exponentiating start + steps
        return cls(s_0*np.exp(path), dt=tp.step, volatility=np.broadcast_to(gp_s.stdevs, logret.shape))

    # Simulates M t-student geometric brownian motions, with N points (N-1 steps of length dt)
    @classmethod
    def fat_tailed_gbm(cls, tp:TrjPar, gp:GaussPar, corr:np.ndarray|None=None,
        s_0:float=S_0, seed:int=SEED):

        # Calculate the parameters for the steps
        tp_s, gp_s = cls.step_par(tp, gp)
        
        # Generate M sets of N-1 t-student distributed log returns
        if corr is None:
            logret = fat_tailed_steps(tp_s, GaussPar(gp_s.means - 0.5*gp_s.stdevs**2, gp_s.stdevs), seed)
        else:
            logret = corr_fat_tailed_steps(tp_s, GaussPar(gp_s.means - 0.5*gp_s.stdevs**2, gp_s.stdevs), corr, seed)

        # Derive the complete log motion
        path = np.hstack((np.zeros((tp_s.N_trj, 1)), np.cumsum(logret, axis=-1)))

        # Path given by exponentiating
        return cls(s_0*np.exp(path), dt=tp.step, volatility=np.broadcast_to(gp_s.stdevs, logret.shape))

    # Generates M markets using EWMA model for volatility
    @classmethod
    def ewma(cls, tp:TrjPar, ep:EwmaPar, corr:np.ndarray|None=None,
        s_0:float=S_0, seed:int=SEED):
             
        # Calculate the parameters for the steps
        tp_s, gp_s = cls.step_par(tp, ep.gauss)

        # Generate all the standard shocks at once (seeding every step would repeat the same number)
        if corr is None:
            shocks = gauss_steps(tp_s, GaussPar(0, 1), seed)
        else:
            shocks = corr_gauss_steps(tp_s, GaussPar(0, 1), corr, seed)

        # Starting volatility of each trajectory, and place for the Portfolio data
        sigma  = np.broadcast_to(gp_s.stdevs, (tp_s.N_trj, 1))
        logret = np.empty_like(shocks)
        vol = np.empty_like(shocks)

        for i in range(tp_s.length):

            # Store the volatility for the day
            vol[:, i:i+1] = sigma

            # Generate the log return using the current volatility
            logret[:, i:i+1] = gp_s.means - 0.5*sigma**2 + sigma*shocks[:, i:i+1]

            # Find the next volatility with the EWMA formula
            sigma = np.sqrt(ep.decay*sigma**2 + (1-ep.decay)*logret[:, i:i+1]**2)

        # Derive the complete log motion
        path = np.hstack((np.zeros((tp.N_trj, 1)), np.cumsum(logret, axis=-1)))

        # Calculate path by exponentiating start + steps
        return cls(s_0*np.exp(path), dt=tp.step, volatility=vol)
