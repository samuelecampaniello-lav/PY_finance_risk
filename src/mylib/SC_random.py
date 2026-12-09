"""
RANDOM NUMBERS GENERATION

There's plenty of random generators in other libraries, and this one is reliant on them.
Remember to choose the seeds accordingly, to allow reproducibility of results.
"""

import numpy as np
from .SC_global import S_0, DAYS_PER_YEAR, T_STUDENT_DOF, SEED
from .SC_classes import TrjPar, RetPar

# Simulates M sets of N normally distributed steps
def gauss_steps(tp:TrjPar, rp:RetPar, seed:int| None=SEED) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Generate MxN matrix (each sequence is a line)
    data = generator.normal(rp.means, rp.stdevs, (tp.N_trj,tp.length) )
    
    # Return the matrix
    return data

# Simulates M sets of N t-student distributed steps
def fat_tailed_steps(tp:TrjPar, rp:RetPar, seed:int| None=SEED) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Select degrees of freedom (usually 4-6)
    df= T_STUDENT_DOF

    # Generate MxN matrix (correctly normalized stdev)
    data = rp.means + rp.stdevs* np.sqrt((df - 2) / df)*generator.standard_t(df=df, size=(tp.N_trj,tp.length))
    
    # Return the matrix
    return data

# Simulates M arithmetic brownian motions, with N points (N-1 steps) of length dt
def abm(
    tp:TrjPar, 
    rp:RetPar, 
    s_0:float|None=S_0, 
    dt:float|None=1/DAYS_PER_YEAR, 
    seed:int|None=SEED
) -> np.ndarray:
    
    # Calculate the parameters for the steps
    tp_s = TrjPar(N_trj= tp.N_trj,    length= tp.length-1)
    rp_s = RetPar(means= rp.means*dt, stdevs= rp.stdevs*np.sqrt(dt))

    # Generate M sets of N normally distributed steps
    steps = gauss_steps(tp_s, rp_s, seed=seed)
    
    # Create M starting points at S_0
    start = np.full((tp.N_trj,1), s_0)

    # Calculate cumulative motions
    motion = s_0 + np.cumsum(steps, axis=-1)

    # Return overall motions
    return np.hstack((start, motion))

# Simulates M geometric brownian motions, with N points (N-1 steps) of length dt
def gbm(
    tp:TrjPar, 
    rp:RetPar, 
    s_0:float|None=S_0, 
    dt:float|None=1/DAYS_PER_YEAR, 
    seed:int|None=SEED
) -> np.ndarray:
    
    # Calculate the parameters for the abm
    rp_a = RetPar(means= rp.means - 0.5*(rp.stdevs**2), stdevs= rp.stdevs)
    
    # Generate M arithmetic brownian motions of length N
    log_path = abm(tp, rp_a, s_0=0, dt=dt, seed=seed)
    
    # Derive geometric motion by exponentiating
    data = s_0 * np.exp(log_path)

    # Return the path
    return data

# Simulates M t-student geometric brownian motions, with N points (N-1 steps) of length dt
def fat_tailed_gbm(
    tp:TrjPar, 
    rp:RetPar, 
    s_0:float|None=S_0, 
    dt:float|None=1/DAYS_PER_YEAR, 
    seed:int|None=SEED
) -> np.ndarray:

    # Calculate the parameters for the steps
    tp_s = TrjPar(N_trj= tp.N_trj,    length= tp.length-1)
    rp_s = RetPar(means= rp.means*dt, stdevs= rp.stdevs*np.sqrt(dt))
    
    # Generate M sets of N-1 t-student distributed returns
    ret = fat_tailed_steps(tp_s, rp_s, seed)
    
    # Derive daily multiplication factors (1+R)
    fact = np.hstack((np.ones((tp.N_trj, 1)), 1 + ret))

    # Return the path given by horizontally multiplied factors
    return s_0*np.cumprod(fact, axis=-1)