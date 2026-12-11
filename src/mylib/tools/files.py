"""
MANAGEMENT OF DATA FILES

Functions for managing files, if not already in a mixin.
Includes path checks shared by every function that touches the data/ directory
"""
from pathlib      import Path
from mylib.config import INPUT_DATA, OUTPUT_DATA, TEMP_DATA


# Dictionary of folders inside data/
DATA_FOLDERS = {"input": INPUT_DATA, "output": OUTPUT_DATA, "temp": TEMP_DATA}


# Checks folder and file name, returns the full path data/<folder>/<filename>
def validate_path(folder:str, filename:str, allowed:tuple[str, ...], default_suffix:str|None=None)-> Path:

    # Refuse any folder that is not among the allowed ones
    if folder not in allowed:
        raise ValueError(f"Folder must be {'/'.join(allowed)}, got {folder!r}")

    # Turn the file name into a Path object
    obj = Path(filename)

    # Refuse names containing folders, only simple names accepted
    if obj.name != filename:
        raise ValueError("Filename must be a plain name, without folders")

    # Add the default suffix if not already there
    if default_suffix is not None and obj.suffix != default_suffix:
        obj = obj.with_name(obj.name + default_suffix)

    # Complete the data path with the directory
    return DATA_FOLDERS[folder] / obj


# Deletes a file from data/<folder>, only one file at a time
def delete_data(folder:str, filename:str, is_missing_ok:bool|None=False) -> None:

    # Stop if the suffix is missing
    if not Path(filename).suffix:
        raise ValueError("Forgot to add the suffix to the file to be deleted")

    # Check and complete the path (input to be cancelled manually)
    path = validate_path(folder, filename, ("output", "temp"))

    # Delete the file 
    # If it is missing, raise FileNotFoundError, unless is_missing_ok is True
    path.unlink(missing_ok=is_missing_ok)
