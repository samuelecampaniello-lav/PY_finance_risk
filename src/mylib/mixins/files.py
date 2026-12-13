"""
DATA FILES TRANSCRIPTION

Mixin for managing the content of the data/ directory.
For functions external to classes, see tools/files.py
"""
import numpy             as     np
import pandas            as     pd
from   mylib.tools.files import validate_path


# Allows a class to read / write data from .csv files
# After the name, annotations allow the use of undefine variable types
class DataFiles:
    data:np.ndarray

    # Reads a csv from data/<folder>, returns the content as matrix
    @staticmethod
    def read_CSV(folder:str, filename:str, **kwargs) -> np.ndarray:

        # Check folder and name, add .csv if not already there
        path = validate_path(folder, filename, ("input", "temp"), default_suffix=".csv")

        # Find the file and read it into a DataFrame
        dframe = pd.read_csv(path, **kwargs)

        # Convert to floats and transpose (one series per row)
        return dframe.to_numpy(dtype=float).T

    # Writes self.data as a .csv into data/<folder>
    def write_CSV(self, folder:str, filename:str, **kwargs):

        # Check folder and name, add .csv if not already there
        path = validate_path(folder, filename, ("output", "temp"), default_suffix=".csv")

        # Make the directory if absent
        path.parent.mkdir(parents=True, exist_ok=True)

        # Make it a matrix and transpose, save as DataFrame
        dframe = pd.DataFrame(np.atleast_2d(self.data).T)

        # Write the data onto the file (without row numbers)
        dframe.to_csv(path, index=False, **kwargs)

