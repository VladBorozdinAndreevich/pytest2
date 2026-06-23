from calc import Calculator
from pytest import mark, raises
from contextlib import nullcontext


@mark.parametrize("a, b, result, exception", [
    (10, 5, 2, nullcontext()),
    (-10, 5, -2, nullcontext()),
    (8, -2, -4, nullcontext()),
    (-4, -1, 4, nullcontext()),
    (5, 0, 0, raises(ZeroDivisionError))
])
def test_division_valid(a, b, result, exception):
    app = Calculator()
    with exception:
        assert app.exec(f"{a} / {b}") == result


@mark.parametrize("a, b, result", [
    (10, 5, 15),
    (4, -2, 2),
    (3, -2, 1),
    (-5, -6, -11)
])
def test_addition_valid(a, b, result):
    app = Calculator()
    assert app.exec(f"{a} + {b}") == result


@mark.parametrize("a, b, result", [
    (10, 5, 5),
    (4, -2, 6),
    (3, -2, 5),
    (-5, -6, 1)
])
def test_subtraction_valid(a, b, result):
    app = Calculator()
    assert app.exec(f"{a} - {b}") == result


@mark.parametrize("a, b, result", [
    (10, 10, 100),
    (4, -2, -8),
    (-3, 3, -9),
    (-5, -6, 30)
])
def test_multiply_valid(a, b, result):
    app = Calculator()
    assert app.exec(f"{a} * {b}") == result


@mark.parametrize("express, result, exception", [
    ([1, "jas", True], False, raises(TypeError)),
    ("3 - 4 8", False, raises(ValueError)),
    ("5 ? 7", False, raises(ValueError)),
    ("fqwu - 4", False, raises(ValueError)),
    ("5 - abc", False, raises(ValueError)),
    ("5 / 0", False, raises(ZeroDivisionError)),
    ("5 // 0", False, raises(ZeroDivisionError)),
    ("5 % 0", False, raises(ZeroDivisionError)),
])
def test_input_valid(express, result, exception):
    app = Calculator()

    with exception:
        assert app.input(express) == result


