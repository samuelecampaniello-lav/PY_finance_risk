"""
ANALYSIS 

More in general, needed math I made myself.
"""

# Returns the factorial of an integer
def factorial (n:int) -> int:
    if n==0 or n==1: 
        return 1
    else:
        F=1
        for i in range(2,n+1):
            F *= i
        return F
