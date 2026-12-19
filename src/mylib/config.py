"""
GLOBAL PARAMETERS

Some variables used throughout my codes.
Keep this file directly inside mylib/: 
ROOT is found counting folders from here.
"""
from pathlib import Path

# Reoccurring parameters
S_0= 100
DAYS_PER_YEAR = 252
T_STUDENT_DOF = 5
EWMA_DECAY = 0.94
SEED = 273

# Useful paths to directories
ROOT = Path(__file__).resolve().parents[2]
INPUT_DATA = ROOT / "data" / "input"
OUTPUT_DATA = ROOT / "data" / "output"
TEMP_DATA = ROOT / "data" / "temp"

# Lists
GENERATORS = {"abm", "gbm", "fat_tailed_gbm", "ewma"}
DATA_FOLDERS = {"input": INPUT_DATA, "output": OUTPUT_DATA, "temp": TEMP_DATA}

