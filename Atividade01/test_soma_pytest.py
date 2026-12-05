import pytest

from operacoes import soma


def test_soma_positivos():
    assert soma(2, 3) == 5


def test_soma_negativos():
    assert soma(-1, -1) == -2


@pytest.mark.parametrize("a,b,esperado", [(2, 3, 5), (-1, -1, -2)])
def test_soma_parametrizado(a, b, esperado):
    assert soma(a, b) == esperado
