"""
APP PARAMETERS

Description of a single control of an app: name, limits, starting value.
"""
from typing import NamedTuple

class Param(NamedTuple):
    name: str                   # must match an argument of model.compute
    lo: float
    hi: float
    init: float
    label: str                  # text shown next to the slider
    step: float|None = None     # None = continuous


