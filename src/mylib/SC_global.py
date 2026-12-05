"""
GLOBAL PARAMETERS

Some variables used throughout my codes
"""

from pathlib import Path

# Reoccurring parameters
DAYS_PER_YEAR = 252
T_STUDENT_DOF = 5

# Useful paths to directories
ROOT = Path(__file__).resolve().parents[2]
INPUT_DATA = ROOT / "data" / "input"
OUTPUT_DATA = ROOT / "data" / "output"
TEMP_DATA = ROOT / "data" / "temp"