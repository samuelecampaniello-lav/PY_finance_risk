from mylib import lista_casuale, numero_casuale, passeggiata_casuale


def test_numero_nell_intervallo():
    x = numero_casuale(5, 10)
    assert 5 <= x <= 10


def test_riproducibile_con_seme():
    assert lista_casuale(5, seme=1) == lista_casuale(5, seme=1)


def test_passeggiata_lunghezza_e_passi():
    percorso = passeggiata_casuale(100, seme=3)
    assert len(percorso) == 101
    assert percorso[0] == 0
    assert all(abs(b - a) == 1 for a, b in zip(percorso, percorso[1:]))
