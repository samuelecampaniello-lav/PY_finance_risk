"""
MANAGEMENT OF DATA FILES

Mainly reading or writing content of the data/ directory
"""

from .SC_global import INPUT_DATA, OUTPUT_DATA, TEMP_DATA
from typing import Optional
from pathlib import Path
import numpy as np
import pandas as pd

# Mixin for managing the data-file transcription
class DataFiles:

    # Reads a csv from data/<folder>, puts content into the .data
    def read_CSV(self, folder: str, filename: str, **kwargs):

        # Refuse any folder that is not input or temp
        if folder not in ("input", "temp"):
            raise ValueError(f"Folder must be input/temp, got {folder!r}")

        # Turn the file name into a Path object
        obj = Path(filename)

        # Refuse names containing folders, only simple names
        if obj.name != filename:
            raise ValueError("Filename must be a plain name, without folders")

        # Add .csv if not already there
        if obj.suffix != ".csv":
            obj = obj.with_name(obj.name + ".csv")

        # Complete the data path
        path = INPUT_DATA / obj if folder == "input" else TEMP_DATA / obj

        # Find the file and read it into a DataFrame
        dframe = pd.read_csv(path, **kwargs)

        # Convert to floats and transpose (one series per row)
        self.data = dframe.to_numpy(dtype=float).T

    # Writes .data as a .csv into data/<folder>
    def write_CSV(self, folder: str, filename: str, **kwargs):

        # Refuse any folder that is not output or temp
        if folder not in ("output", "temp"):
            raise ValueError(f"Folder must be output/temp, got {folder!r}")

        # Turn the file name into a Path object
        obj = Path(filename)

        # Refuse names containing folders, only simple names
        if obj.name != filename:
            raise ValueError("Filename must be a plain name, without folders")

        # Add .csv if not already there
        if obj.suffix != ".csv":
            obj = obj.with_name(obj.name + ".csv")

        # Complete the data path
        path = OUTPUT_DATA / obj if folder == "output" else TEMP_DATA / obj

        # Make the directory if absent
        path.parent.mkdir(parents=True, exist_ok=True)

        # Make it a matrix and transpose, save as DataFrame
        dframe = pd.DataFrame(np.atleast_2d(self.data).T)

        # Write it without the row numbers
        dframe.to_csv(path, index=False, **kwargs)


# Deletes a file from data/<folder>, only one file at a time
def delete_data(folder: str, filename: str, is_missing_ok:bool|None=False) -> None:

    # Refuse any folder that is not output, temp or input
    if folder not in ("output", "temp", "input"):
        raise ValueError(f"Folder must be input/output/temp, got {folder!r}")
    
    # Turn the file name into a Path object
    obj = Path(filename)

    # Refuse names containing folders, only simple names
    if obj.name != filename:
        raise ValueError("Filename must be a plain name, without folders")

    # Stop if the suffix is missing (flexible for various file types)
    if not obj.suffix:
        raise ValueError(f"Forgot to add the suffix to the file to be deleted")

    # Complete the data path
    if folder == "output":
        path = OUTPUT_DATA / obj 
    elif folder == "temp":
        path = TEMP_DATA / obj
    else:
        path = INPUT_DATA / obj

    # Delete the file; if it is missing, raise FileNotFoundError, unless is_missing_ok is True
    path.unlink(missing_ok=is_missing_ok)
