import pytest
from datetime import date
from project import (
    parse_date,
    reduce_number,
    calculate_life_path,
    calculate_expression_number,
    calculate_soul_urge_number,
    get_meaning,
)


def test_parse_date_valid():
    assert parse_date("1990-01-15") == date(1990, 1, 15)


def test_parse_date_invalid_format():
    with pytest.raises(ValueError):
        parse_date("15-01-1990")


def test_parse_date_invalid_calendar():
    with pytest.raises(ValueError):
        parse_date("2023-02-30")


def test_reduce_number():
    assert reduce_number(10) == 1
    assert reduce_number(29) == 11  # master number preserved
    assert reduce_number(38) == 11
    assert reduce_number(22) == 22
    assert reduce_number(33) == 33
    assert reduce_number(7) == 7


def test_calculate_life_path():
    # 1990-01-15 digits sum: 1+9+9+0+0+1+1+5=26 -> 8
    assert calculate_life_path(date(1990, 1, 15)) == 8


def test_calculate_expression_number():
    # "John" J(1)+O(6)+H(8)+N(5)=20 -> 2
    assert calculate_expression_number("John") == 2


def test_calculate_soul_urge_number():
    # "John" vowels: O(6) -> 6
    assert calculate_soul_urge_number("John") == 6
    # "Alice" vowels: A(1)+I(9)+E(5)=15 -> 6
    assert calculate_soul_urge_number("Alice") == 6


def test_get_meaning():
    assert "Leadership" in get_meaning(1)
    assert "Master Intuitive" in get_meaning(11)
    assert get_meaning(99) == "Unknown number."
