"""
RANDOM NUMBERS GENERATION

There's plenty of random generators in other libraries, and this one is reliant on them.
Remember to choose the seeds accordingly, to allow reproducibility of results.
"""

import numpy        as     np
from   mylib.config import T_STUDENT_DOF, SEED
from   mylib.params import TrjPar, GaussPar


# Simulates M sets of N normally distributed steps
def gauss_steps(tp:TrjPar, gp:GaussPar, seed:int| None=SEED) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Return MxN matrix (each sequence is a line)
    return generator.normal(gp.means, gp.stdevs, (tp.N_trj,tp.length) )


# Simulates M sets of N t-student distributed steps
def fat_tailed_steps(tp:TrjPar, gp:GaussPar, seed:int| None=SEED) -> np.ndarray:

    # Initialize random number generator
    generator = np.random.default_rng(seed)

    # Select degrees of freedom (usually 4-6)
    df= T_STUDENT_DOF

    # Return MxN matrix (correctly normalized stdev)
    return (gp.means + gp.stdevs* np.sqrt((df - 2) / df)*generator.standard_t(df=df, size=(tp.N_trj,tp.length)))
    
