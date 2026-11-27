
from fuel import calculate_fuel_cost

def test_petrol_cost():
    assert calculate_fuel_cost("petrol", 10, 100) == 1000

def test_diesel_cost():
    assert calculate_fuel_cost("diesel", 10, 90) == 900

def test_large_quantity():
    assert calculate_fuel_cost("petrol", 20, 100) == 2000

def test_small_quantity():
    assert calculate_fuel_cost("diesel", 5, 90) == 450

def test_invalid_fuel():
    assert calculate_fuel_cost("kerosene", 10, 100) == 0

def test_uppercase_fuel():
    assert calculate_fuel_cost("PETROL", 10, 100) == 1000
