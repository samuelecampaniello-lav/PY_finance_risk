"""
MYLIB: PERSONAL LIBRARY

This file works as a package for all written functions: from mylib import <function_name>
Remember to always add here the new functions.
"""

import random as rnd
from .SC_analysis import factorial
from .SC_random import lista_casuale, numero_casuale, passeggiata_casuale

__all__ = [
    "factorial",
    "lista_casuale",
    "numero_casuale",
    "passeggiata_casuale",
]
