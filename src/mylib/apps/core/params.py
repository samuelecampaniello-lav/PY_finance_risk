"""
BASE APP PARAMETERS

Description of a single control of an app, whatever that may be.
"""
from typing import NamedTuple

# Class of parameters for input values
class VisualizerPar(NamedTuple):

    name: str                   # Model of parameter; must match an argument of model.compute
    lo: float                   # Minimum value
    hi: float                   # Maximum value
    init: float                 # Initial value
    label: str                  # Text shown next to the slider
    step: float|None = None     # Step of the parameter, None = continuous


