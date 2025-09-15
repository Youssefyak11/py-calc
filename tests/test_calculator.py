import math
import pytest
import calculator as calc

def test_add():
    assert calc.add(2, 3) == 5
    assert calc.add(-1, 1) == 0

def test_subtract():
    assert calc.subtract(5, 3) == 2
    assert calc.subtract(0, 3) == -3

def test_multiply():
    assert calc.multiply(4, 3) == 12
    assert calc.multiply(-2, 3) == -6

def test_divide_normal():
    assert calc.divide(10, 2) == 5
    assert math.isclose(calc.divide(7, 2), 3.5)

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        calc.divide(1, 0)
