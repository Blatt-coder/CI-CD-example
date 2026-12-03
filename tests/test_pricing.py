import pytest

from app.pricing import calculate_price


def test_small_costs_10():
    assert calculate_price("small") == 10


def test_medium_costs_12():
    assert calculate_price("medium") == 12


def test_large_costs_14():
    assert calculate_price("large") == 14


def test_large_with_extra_shot_costs_17():
    assert calculate_price("large", extra_shot=True) == 17


def test_uppercase_size_works():
    assert calculate_price("LARGE") == 14


def test_unknown_size_raises_error():
    with pytest.raises(ValueError):
        calculate_price("huge")


def test_empty_size_raises_error():
    with pytest.raises(ValueError):
        calculate_price("")
