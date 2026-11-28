"""Programma di esempio.

Si lancia dalla radice del progetto con:  make run PROG=esempio
oppure direttamente con:                  python scripts/esempio.py
"""

from mylib import media, passeggiata_casuale, radici_secondo_grado, somma


def main() -> None:
    print("2 + 3 =", somma(2, 3))

    x1, x2 = radici_secondo_grado(1, -3, 2)
    print("Radici di x^2 - 3x + 2:", x1, x2)

    percorso = passeggiata_casuale(10, seme=42)
    print("Passeggiata casuale:", percorso)
    print("Media delle posizioni:", media(percorso))


if __name__ == "__main__":
    main()
