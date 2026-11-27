
import sys

def calculate_fuel_cost(fuel_type, quantity, price):

    if fuel_type.lower() == "petrol":
        total = quantity * price

    elif fuel_type.lower() == "diesel":
        total = quantity * price

    else:
        return 0

    return total


if __name__ == "__main__":

    if len(sys.argv) != 4:
        print("Usage: python fuel.py fuel_type quantity price")
        sys.exit(1)

    fuel_type = sys.argv[1]
    quantity = float(sys.argv[2])
    price = float(sys.argv[3])

    total = calculate_fuel_cost(fuel_type, quantity, price)

    print("Petrol Pump Fuel Bill")
    print("Fuel Type:", fuel_type)
    print("Quantity:", quantity, "Litres")
    print("Price Per Litre: Rs.", price)
    print("Total Fuel Cost: Rs.", total)
