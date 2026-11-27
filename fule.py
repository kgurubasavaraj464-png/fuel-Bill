
import sys

def calculate_fuel_cost(fuel_type, quantity, price):

    if fuel_type.lower() == "petrol":
        total = quantity * price

    elif fuel_type.lower() == "diesel":
        total = quantity * price

    else:
        return {
            "total": 0,
            "discount": 0,
            "payable": 0
        }

    if total > 2000:
        discount = total * 5 / 100
    else:
        discount = 0

    payable = total - discount

    return {
        "total": total,
        "discount": discount,
        "payable": payable
    }


if __name__ == "__main__":

    if len(sys.argv) != 4:
        print("Usage: python fuel.py fuel_type quantity price")
        sys.exit(1)

    fuel_type = sys.argv[1]
    quantity = float(sys.argv[2])
    price = float(sys.argv[3])

    bill = calculate_fuel_cost(fuel_type, quantity, price)

    print("Petrol Pump Fuel Bill")
    print("Fuel Type:", fuel_type)
    print("Quantity:", quantity, "Litres")
    print("Price Per Litre: Rs.", price)
    print("Total Fuel Cost: Rs.", bill["total"])
    print("Discount: Rs.", bill["discount"])
    print("Final Payable Amount: Rs.", bill["payable"])
