"""Funzioni per generare numeri casuali.

Il file si chiama casuale.py e non random.py per non oscurare il modulo
random della libreria standard.

Il parametro `seme` rende i risultati riproducibili: con lo stesso seme
si ottiene sempre lo stesso risultato. Senza seme (None) il risultato
cambia a ogni chiamata.
"""

import random


def numero_casuale(
    minimo: float = 0.0, massimo: float = 1.0, seme: int | None = None
) -> float:
    """Un numero casuale uniforme tra minimo e massimo."""
    generatore = random.Random(seme)
    return generatore.uniform(minimo, massimo)


def lista_casuale(
    n: int, minimo: float = 0.0, massimo: float = 1.0, seme: int | None = None
) -> list[float]:
    """Lista di n numeri casuali uniformi tra minimo e massimo."""
    generatore = random.Random(seme)
    return [generatore.uniform(minimo, massimo) for _ in range(n)]


def passeggiata_casuale(n_passi: int, seme: int | None = None) -> list[float]:
    """Passeggiata casuale: parte da 0 e a ogni passo fa +1 o -1.

    Restituisce la lista delle posizioni, lunga n_passi + 1.
    """
    generatore = random.Random(seme)
    posizione = 0.0
    percorso = [posizione]
    for _ in range(n_passi):
        posizione += generatore.choice([-1.0, 1.0])
        percorso.append(posizione)
    return percorso
