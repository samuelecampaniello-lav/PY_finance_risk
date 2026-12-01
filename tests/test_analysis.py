from math import factorial as factorial_standard

import pytest

from mylib import factorial


def test_factorial_come_libreria_standard():
    for n in range(0, 15):
        assert factorial(n) == factorial_standard(n)


def test_factorial_rifiuta_float():
    with pytest.raises(TypeError):
        factorial(3.5)


def test_factorial_rifiuta_negativi():
    with pytest.raises(ValueError):
        factorial(-1)