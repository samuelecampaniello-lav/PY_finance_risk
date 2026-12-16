"""
RANDOM NUMBERS GENERATION

There's plenty of random generators in other libraries, and this one is reliant on them.
Remember to choose the seeds accordingly, to allow reproducibility of results.
"""

import numpy        as     np
from   scipy.stats  import multivariate_t
from   mylib.config import T_STUDENT_DOF, SEED
from   mylib.params import TrjPar, GaussPar


# Simulates M sets of N normally distributed steps
def gauss_steps(tp:TrjPar, gp:GaussPar, seed:int=SEED) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Return MxN matrix (each sequence is a line)
    return generator.normal(gp.means, gp.stdevs, (tp.N_trj,tp.length) )


# Simulates M sets of N t-student distributed steps
def fat_tailed_steps(tp:TrjPar, gp:GaussPar, seed:int=SEED) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Select degrees of freedom (usually 4-6)
    df= T_STUDENT_DOF

    # Return MxN matrix (correctly normalized stdev)
    return (gp.means + gp.stdevs* np.sqrt((df - 2) / df)*generator.standard_t(df=df, size=(tp.N_trj,tp.length)))
    

# Simulates M sets of N normally distributed steps with given correlation
def corr_gauss_steps(tp:TrjPar, gp:GaussPar, correl:np.ndarray, seed:int=SEED) -> np.ndarray:

    # Impose correct geometry and check the correlation matrix is well defined
    correl = np.asarray(correl, dtype=float)
    if correl.shape != (tp.N_trj, tp.N_trj):
        raise ValueError("Correlation matrix must have shape (M, M)")
    if not np.allclose(correl, correl.T):
        raise ValueError("Correlation matrix must be symmetric")
    if not np.allclose(np.diag(correl), 1):
        raise ValueError("Correlation matrix must have 1s on the diagonal")
    
    # Cholesky decomposition (fail if matrix is not positive definite)
    try:
        cholesky = np.linalg.cholesky(correl)
    except np.linalg.LinAlgError:
        raise ValueError("Correlation matrix is not positive definite") from None

    # Make standard random steps correlated
    corr = cholesky @ gauss_steps(tp, GaussPar(0, 1), seed)

    # Correct with drift and stdevs
    return gp.means + gp.stdevs*corr


# Simulates M sets of N normally distributed steps with given correlation
def corr_fat_tailed_steps(tp:TrjPar, gp:GaussPar, correl:np.ndarray, seed:int=SEED) -> np.ndarray:

    # Impose correct geometry and check the correlation matrix is well defined
    correl = np.asarray(correl, dtype=float)
    if correl.shape != (tp.N_trj, tp.N_trj):
        raise ValueError("Correlation matrix must have shape (M, M)")
    if not np.allclose(correl, correl.T):
        raise ValueError("Correlation matrix must be symmetric")
    if not np.allclose(np.diag(correl), 1):
        raise ValueError("Correlation matrix must have 1s on the diagonal")
    
    # Calculate the normalized parameters for multivariate t-student
    shape = correl * (T_STUDENT_DOF - 2) / T_STUDENT_DOF

    # Generate M correlated values for each day
    t_rand = multivariate_t(shape=shape, df=T_STUDENT_DOF).rvs(size=tp.length, random_state=seed)

    # Correct the shape for our usual rules
    corr = t_rand.reshape(tp.length, -1).T

    # Correct with drift and stdevs
    return gp.means + gp.stdevs*corr



