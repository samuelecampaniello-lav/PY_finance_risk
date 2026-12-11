"""
DATA FILES TRANSCRIPTION

Mixin for reading or writing the content of the data/ directory.
REQUIRES: self.data  (matrix M x N)
"""

import numpy as np
import pandas as pd
from mylib.tools.files import resolve_path


class DataFiles:

    # Reads a csv from data/<folder>, returns the content as matrix
    @staticmethod
    def read_CSV(folder: str, filename: str, **kwargs) -> np.ndarray:

        # Check folder and name, add .csv if not already there
        path = resolve_path(folder, filename, ("input", "temp"), default_suffix=".csv")

        # Find the file and read it into a DataFrame
        dframe = pd.read_csv(path, **kwargs)

        # Convert to floats and transpose (one series per row)
        return dframe.to_numpy(dtype=float).T

    # Writes .data as a .csv into data/<folder>
    def write_CSV(self, folder: str, filename: str, **kwargs):

        # Check folder and name, add .csv if not already there
        path = resolve_path(folder, filename, ("output", "temp"), default_suffix=".csv")

        # Make the directory if absent
        path.parent.mkdir(parents=True, exist_ok=True)

        # Make it a matrix and transpose, save as DataFrame
        dframe = pd.DataFrame(np.atleast_2d(self.data).T)

        # Write it without the row numbers
        dframe.to_csv(path, index=False, **kwargs)
