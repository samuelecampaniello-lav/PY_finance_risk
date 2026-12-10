"""
RANDOM NUMBERS GENERATION

There's plenty of random generators in other libraries, and this one is reliant on them.
Remember to choose the seeds accordingly, to allow reproducibility of results.
"""

import numpy as np
from .SC_global import S_0, DAYS_PER_YEAR, T_STUDENT_DOF, SEED
from .SC_classes import TrjPar, GaussPar, Returns

# Simulates M sets of N normally distributed steps
def gauss_steps(tp:TrjPar, gp:GaussPar, seed:int| None=SEED) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Generate MxN matrix (each sequence is a line)
    data = generator.normal(gp.means, gp.stdevs, (tp.N_trj,tp.length) )
    
    # Return the matrix
    return data

# Simulates M sets of N t-student distributed steps
def fat_tailed_steps(tp:TrjPar, gp:GaussPar, seed:int| None=SEED) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Select degrees of freedom (usually 4-6)
    df= T_STUDENT_DOF

    # Generate MxN matrix (correctly normalized stdev)
    data = gp.means + gp.stdevs* np.sqrt((df - 2) / df)*generator.standard_t(df=df, size=(tp.N_trj,tp.length))
    
    # Return the matrix
    return data

# For generating Assets
class MarketGeneration:

    # Simulates M arithmetic brownian motions, with N points (N-1 steps) of length dt
    def abm(
        self,
        tp:TrjPar,
        gp:GaussPar,
        s_0:float|None=S_0, 
        seed:int|None=SEED
    ):
        
        # Calculate the parameters for the steps
        tp_s = TrjPar(N_trj= tp.N_trj, length= tp.length-1, dt_y= tp.step)
        gp_s = GaussPar(means= gp.means*tp_s.step, stdevs= gp.stdevs*np.sqrt(tp_s.step))

        # Generate M sets of N normally distributed steps
        steps = gauss_steps(tp_s, gp_s, seed=seed)
        
        # Create M starting points at S_0
        start = np.full((tp_s.N_trj,1), s_0)

        # Calculate cumulative motions
        motion = s_0 + np.cumsum(steps, axis=-1)

        # Store overall motions
        self.data = np.hstack((start, motion))

        # Calculate returns
        self.returns= Returns(self.data)

    # Simulates M geometric brownian motions, with N points (N-1 steps) of length dt
    def gbm(
        self,
        tp:TrjPar,
        gp:GaussPar, 
        s_0:float|None=S_0, 
        seed:int|None=SEED
    ):
        
        # Calculate the parameters for the abm
        gp_a = GaussPar(means= gp.means - 0.5*(gp.stdevs**2), stdevs= gp.stdevs)
        
        # Generate M arithmetic brownian motions of length N
        log_path = self.abm(tp, gp_a, s_0=0, dt=tp.step, seed=seed)
        
        # Derive geometric motion by exponentiating
        self.data = s_0 * np.exp(log_path)

        # Calculate returns
        self.returns= Returns(self.data)

    # Simulates M t-student geometric brownian motions, with N points (N-1 steps) of length dt
    def fat_tailed_gbm(
        self, 
        tp:TrjPar,
        gp:GaussPar,
        s_0:float|None=S_0, 
        seed:int|None=SEED
    ):

        # Calculate the parameters for the steps
        tp_s = TrjPar(N_trj= tp.N_trj, length= tp.length-1, dt_y= tp.step)
        gp_s = GaussPar(means= gp.means*tp_s.step, stdevs= gp.stdevs*np.sqrt(tp_s.step))
        
        # Generate M sets of N-1 t-student distributed returns
        ret = fat_tailed_steps(tp_s, gp_s, seed)
        
        # Derive daily multiplication factors (1+R)
        fact = np.hstack((np.ones((tp_s.N_trj, 1)), 1 + ret))

        # Store the path given by horizontally multiplied factors
        self.data = s_0*np.cumprod(fact, axis=-1)

        # Calculate returns
        self.returns= Returns(self.data)

