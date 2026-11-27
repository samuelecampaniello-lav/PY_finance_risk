"""mylib: la tua libreria personale.

Questo file rende la cartella un pacchetto e riesporta le funzioni, così
negli script basta scrivere: from mylib import somma
Ogni volta che aggiungi una funzione nuova, aggiungila qui (import e __all__).
"""

from .algebra import media, prodotto, radici_secondo_grado, somma
from .casuale import lista_casuale, numero_casuale, passeggiata_casuale

__all__ = [
    "media",
    "prodotto",
    "radici_secondo_grado",
    "somma",
    "lista_casuale",
    "numero_casuale",
    "passeggiata_casuale",
]
