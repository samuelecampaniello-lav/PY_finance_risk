"""
EXAMPLE PROGRAM

Run from root with:  make run PROG=example  or  python scripts/example.py
"""

import mylib as SC

# Main
def main() -> None:
    R = SC.rnd.randint(0,10)
    print(R,"! =", SC.factorial(R))


# These lines ensure the main function, as defined above, 
# is run when the program is called
if __name__ == "__main__":
    main()
