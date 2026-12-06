import pytest
from src.translator import ConfigTranslator


def test_numbers():
    """Тест чисел и простых констант."""
    text = "(define a 5)\nb = !{a a +}"
    t = ConfigTranslator(text)
    res = t.translate()
    assert "b = 10" in res


def test_arrays():
    """Тест массивов."""
    text = "arr = [ 1; 2; 3 ]"
    t = ConfigTranslator(text)
    res = t.translate()
    assert "arr = [1, 2, 3]" in res


def test_operations():
    """Тест операций sqrt и pow."""
    text = "a = !{4 sqrt}\nb = !{2 3 pow}"
    t = ConfigTranslator(text)
    res = t.translate()
    assert "a = 2.0" in res
    assert "b = 8.0" in res
