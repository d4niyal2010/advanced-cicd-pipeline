import pytest
from app import calculate_total

def test_valid_order():
     assert calculate_total(5, 20) == 100

def test_zero_quantity():
     with pytest.raises(ValueError):
        calculate_total(0, 20)

def test_negative_price():
    with pytest.raises(ValueError):
        calculate_total(0, -20)

def test_decimal_price():
    assert calculate_total(3, 19.99) == 59.97
