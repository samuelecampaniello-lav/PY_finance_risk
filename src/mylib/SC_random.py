"""
RANDOM NUMBERS GENERATION

There's plenty of random generators in other libraries, and this one is reliant on them.
Remember to choose the seeds accordingly, to allow reproducibility of results.
"""

import numpy as np

# simulates M sets of N normally distributed steps
def gauss_steps(mu:float, sigma:float, N:int, M:int, seed:int ) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Generate MxN matrix (each sequence is a line)
    steps = generator.normal(mu, sigma, (M,N) )
    
    # Return the matrix
    return steps


# simulates M arithmetic brownian motions, with N points (N-1 steps) of length dt
def abm(S_0:float, mu:float, sigma:float, dt:float, N:int, M:int, seed:int | None=None) -> np.ndarray:
    
    # Generate M sets of N normally distributed steps
    steps = gauss_steps(mu*dt, sigma* np.sqrt(dt), N-1, M, seed)
    
    # Create M starting points at S_0
    start = np.full((M,1), S_0)

    # Calculate cumulative motions (1=sum over lines)
    motion = S_0 + np.cumsum(steps, 1)

    # Return overall motions
    return np.hstack((start, motion))


# simulates M geometric brownian motions, with N points (N-1 steps) of length dt
def gbm(S_0:float, mu:float, sigma:float, dt:float, N:int, M:int, seed:int | None=None) -> np.ndarray:
    
    # Generate M arithmetic brownian motions of length N
    log_path = abm(0 ,mu*dt - (sigma**2)/2, sigma, dt, N, M, seed)
    
    # Derive geometric motion by exponentiating
    actual_path = S_0 * np.exp(log_path)

    # Return the path
    return actual_path

