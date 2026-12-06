"""
RANDOM NUMBERS GENERATION

There's plenty of random generators in other libraries, and this one is reliant on them.
Remember to choose the seeds accordingly, to allow reproducibility of results.
"""

import numpy as np
from .SC_global import T_STUDENT_DOF

# Simulates M sets of N normally distributed steps
def gauss_steps(mu:float, sigma:float, N:int, M:int, seed:int| None=None) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Generate MxN matrix (each sequence is a line)
    steps = generator.normal(mu, sigma, (M,N) )
    
    # Return the matrix
    return steps

# Simulates M sets of N t-student distributed steps
def fat_tailed_steps(mu:float, sigma:float, N:int, M:int, seed:int| None=None) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Select degrees of freedom (usually 4-6)
    df= T_STUDENT_DOF

    # Generate MxN matrix (correctly normalized stdev)
    steps = mu + sigma* np.sqrt((df - 2) / df)*generator.standard_t(df=df, size=(M,N))
    
    # Return the matrix
    return steps

# Simulates M arithmetic brownian motions, with N points (N-1 steps) of length dt
def abm(S_0:float, mu:float, sigma:float, dt:float, N:int, M:int, seed:int | None=None) -> np.ndarray:
    
    # Generate M sets of N normally distributed steps
    steps = gauss_steps(mu*dt, sigma* np.sqrt(dt), N-1, M, seed)
    
    # Create M starting points at S_0
    start = np.full((M,1), S_0)

    # Calculate cumulative motions (1=sum over lines)
    motion = S_0 + np.cumsum(steps, 1)

    # Return overall motions
    return np.hstack((start, motion))

# Simulates M geometric brownian motions, with N points (N-1 steps) of length dt
def gbm(S_0:float, mu:float, sigma:float, dt:float, N:int, M:int, seed:int | None=None) -> np.ndarray:
    
    # Generate M arithmetic brownian motions of length N
    log_path = abm(0 ,mu*dt - (sigma**2)/2, sigma, dt, N, M, seed)
    
    # Derive geometric motion by exponentiating
    actual_path = S_0 * np.exp(log_path)

    # Return the path
    return actual_path

# Simulates M t-student geometric brownian motions, with N points (N-1 steps) of length dt
def fat_tailed_gbm(S_0:float, mu:float, sigma:float, dt:float, N:int, M:int, seed:int | None=None) -> np.ndarray:
    
    # Generate M sets of N-1 t-student distributed returns
    ret = fat_tailed_steps(mu*dt, sigma*np.sqrt(dt), N-1, M, seed)
    
    # Derive daily multiplication factors (1+R)
    fact = np.hstack((np.ones((M, 1)), 1 + ret))

    # Return the path given by horizontally multiplied factors
    return S_0*np.cumprod(fact, 1)