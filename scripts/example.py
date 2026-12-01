"""
EXAMPLE PROGRAM

Run from root with:  make run PROG=example  or  python scripts/example.py
"""

import mylib as SC

def main() -> None:
    R = SC.rnd.randint(0,10)
    print(R,"! =", SC.factorial(R))


if __name__ == "__main__":
    main()
