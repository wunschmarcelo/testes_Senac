import pytest
from ex4 import Calculadora

@pytest.fixture
def calc():
    return Calculadora()

def test_soma(calc):
    assert calc.soma(2, 3) == 5

def test_subtracao(calc):
    assert calc.subtracao(10, 4) == 6

def test_multiplicacao(calc):
    assert calc.multiplicacao(3, 5) == 15

def test_divisao(calc):
    assert calc.divisao(10, 2) == 5

def test_divisao_por_zero(calc):
    with pytest.raises(ValueError):
        calc.divisao(10, 0)