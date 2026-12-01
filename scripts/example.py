"""
EXAMPLE PROGRAM

Run from root with:  make run PROG=example  or  python scripts/example.py
"""

from pathlib import Path
import mylib as SC
ROOT = Path(__file__).resolve().parent.parent

# Main
def main() -> None:
    R = SC.rnd.randint(0,10)
    print(R,"! =", SC.factorial(R))


# These lines ensure the main function, as defined above, 
# is run when the program is called
if __name__ == "__main__":
    main()
