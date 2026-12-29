import pytest
from crystal.calculations.calculator import calculate
def test_basic_arithmetic(): assert calculate('2 + 3 * 4') == 14
def test_parentheses_and_power(): assert calculate('(2 + 3) ** 2') == 25
def test_math_functions(): assert calculate('sqrt(81)') == 9
def test_rejects_python_execution():
    with pytest.raises(ValueError): calculate("__import__('os').system('echo unsafe')")
def test_rejects_unknown_names():
    with pytest.raises(ValueError): calculate('secret + 2')
