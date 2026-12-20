from decimal import Decimal

import pytest

from Calculator_LR1 import calculate, format_number, parse_number


@pytest.mark.parametrize(
    "text, expected",
    [
        ("12", Decimal("12")),
        ("-7", Decimal("-7")),
        ("+5", Decimal("5")),
        ("0", Decimal("0")),
        ("0,1", Decimal("0.1")),
        ("2.50", Decimal("2.50")),
        ("  15  ", Decimal("15")),
        ("1" * 24, Decimal("1" * 24)),
    ],
)
def test_parse_valid_number(text, expected):
    result = parse_number(text)

    assert isinstance(result, Decimal)
    assert result == expected


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   ",
        "abc",
        "1 2",
        "1,2,3",
        "1.2.3",
        "1e3",
        "1" * 25,
    ],
)
def test_parse_invalid_number(text):
    with pytest.raises(ValueError, match="Введите два числа"):
        parse_number(text)


@pytest.mark.parametrize(
    "left, operation, right, expected",
    [
        ("2", "+", "3", "5"),
        ("-2", "+", "3", "1"),
        ("0.1", "+", "0.2", "0.3"),
        ("8", "−", "3", "5"),
        ("3", "−", "8", "-5"),
        ("2", "×", "4", "8"),
        ("-2", "×", "4", "-8"),
        ("5", "×", "0", "0"),
        ("8", "÷", "2", "4"),
        ("1", "÷", "4", "0.25"),
        ("-9", "÷", "3", "-3"),
    ],
)
def test_calculate(left, operation, right, expected):
    result = calculate(
        Decimal(left),
        operation,
        Decimal(right),
    )

    assert result == Decimal(expected)


@pytest.mark.parametrize("left", ["0", "8", "-5", "0.1"])
def test_division_by_zero(left):
    with pytest.raises(
        ZeroDivisionError,
        match="На ноль делить нельзя",
    ):
        calculate(Decimal(left), "÷", Decimal("0"))


@pytest.mark.parametrize(
    "number, expected",
    [
        ("0", "0"),
        ("-0.00", "0"),
        ("12", "12"),
        ("12.000", "12"),
        ("2.500", "2,5"),
        ("-0.1250", "-0,125"),
        ("100.0100", "100,01"),
    ],
)
def test_format_number(number, expected):
    assert format_number(Decimal(number)) == expected