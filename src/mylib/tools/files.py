"""
MANAGEMENT OF DATA FILES

Path checks shared by every function that touches the data/ directory
"""

from pathlib import Path
from mylib.config import INPUT_DATA, OUTPUT_DATA, TEMP_DATA

# Folders inside data/
_BASES = {"input": INPUT_DATA, "output": OUTPUT_DATA, "temp": TEMP_DATA}


# Checks folder and file name, returns the full path data/<folder>/<filename>
def resolve_path(folder: str, filename: str, allowed: tuple[str, ...], default_suffix: str|None=None) -> Path:

    # Refuse any folder that is not among the allowed ones
    if folder not in allowed:
        raise ValueError(f"Folder must be {'/'.join(allowed)}, got {folder!r}")

    # Turn the file name into a Path object
    obj = Path(filename)

    # Refuse names containing folders, only simple names
    if obj.name != filename:
        raise ValueError("Filename must be a plain name, without folders")

    # Add the default suffix if not already there
    if default_suffix is not None and obj.suffix != default_suffix:
        obj = obj.with_name(obj.name + default_suffix)

    # Complete the data path
    return _BASES[folder] / obj


# Deletes a file from data/<folder>, only one file at a time
def delete_data(folder: str, filename: str, is_missing_ok:bool|None=False) -> None:

    # Stop if the suffix is missing (flexible for various file types)
    if not Path(filename).suffix:
        raise ValueError("Forgot to add the suffix to the file to be deleted")

    # Check and complete the path
    path = resolve_path(folder, filename, ("output", "temp", "input"))

    # Delete the file; if it is missing, raise FileNotFoundError, unless is_missing_ok is True
    path.unlink(missing_ok=is_missing_ok)
