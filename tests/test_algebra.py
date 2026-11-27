import pytest

from mylib import media, prodotto, radici_secondo_grado, somma


def test_somma():
    assert somma(2, 3) == 5


def test_prodotto():
    assert prodotto(4, 2.5) == 10


def test_media():
    assert media([1, 2, 3, 4]) == pytest.approx(2.5)


def test_media_lista_vuota():
    with pytest.raises(ValueError):
        media([])


def test_radici_secondo_grado():
    assert radici_secondo_grado(1, -3, 2) == (1.0, 2.0)


def test_radici_nessuna_reale():
    with pytest.raises(ValueError):
        radici_secondo_grado(1, 0, 1)
