
from fuel import calculate_fuel_cost

# Petrol and Diesel calculations

def test_petrol_cost():
    bill = calculate_fuel_cost("petrol", 10, 100)
    assert bill["total"] == 1000

def test_diesel_cost():
    bill = calculate_fuel_cost("diesel", 10, 90)
    assert bill["total"] == 900


# Discount calculation tests

def test_no_discount():
    bill = calculate_fuel_cost("petrol", 20, 100)
    assert bill["discount"] == 0
    assert bill["payable"] == 2000

def test_5_percent_discount():
    bill = calculate_fuel_cost("petrol", 30, 100)
    assert bill["discount"] == 150
    assert bill["payable"] == 2850

def test_diesel_discount():
    bill = calculate_fuel_cost("diesel", 30, 100)
    assert bill["discount"] == 150
    assert bill["payable"] == 2850


# Final payable amount test

def test_final_amount():
    bill = calculate_fuel_cost("petrol", 25, 100)
    assert bill["total"] == 2500
    assert bill["discount"] == 125
    assert bill["payable"] == 2375


# Invalid fuel test

def test_invalid_fuel():
    bill = calculate_fuel_cost("kerosene", 10, 100)
    assert bill["total"] == 0
    assert bill["discount"] == 0
    assert bill["payable"] == 0
