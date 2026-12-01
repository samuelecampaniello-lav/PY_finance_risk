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

"""
def somma(a: float, b: float) -> float:
    Restituisce la somma di a e b.
    return a + b


def prodotto(a: float, b: float) -> float:
    Restituisce il prodotto di a e b
    return a * b


def media(valori: list[float]) -> float:
    Media aritmetica di una lista non vuota di numeri.

    Solleva ValueError se la lista è vuota.
    
    if not valori:
        raise ValueError("La lista non può essere vuota")
    return sum(valori) / len(valori)


def radici_secondo_grado(a: float, b: float, c: float) -> tuple[float, float]:
    Radici reali di a*x^2 + b*x + c = 0, in ordine crescente.

    Solleva ValueError se a == 0 o se non esistono radici reali.
    
    if a == 0:
        raise ValueError("a deve essere diverso da zero")
    delta = b * b - 4 * a * c
    if delta < 0:
        raise ValueError("Nessuna radice reale (delta negativo)")
    radice = sqrt(delta)
    x1 = (-b - radice) / (2 * a)
    x2 = (-b + radice) / (2 * a)
    return (min(x1, x2), max(x1, x2))
 """