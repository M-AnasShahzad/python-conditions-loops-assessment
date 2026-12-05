"""
Smart Pharmacy Inventory and Sales System
Processes medicine sales, tracks stock, and calculates daily revenue.
"""

def get_non_empty_name(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Medicine name cannot be empty. Please try again.")


def get_non_negative_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            print("Please enter a whole number that is zero or greater.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_non_negative_price(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Price cannot be negative.")
        except ValueError:
            print("Invalid input. Enter a valid price.")


def main():
    print("=" * 48)
    print("       SMART PHARMACY INVENTORY AND SALES")
    print("=" * 48)

    medicine_count = get_non_negative_integer("How many medicines will you process? ")

    total_revenue = 0.0       # Accumulator for all sales
    restock_count = 0         # Counter for medicines with low remaining stock

    for medicine_number in range(1, medicine_count + 1):
        print(f"\n--- Medicine {medicine_number} of {medicine_count} ---")

        medicine_name = get_non_empty_name("Medicine name: ")
        stock = get_non_negative_integer("Available stock: ")
        unit_price = get_non_negative_price("Price per unit (Rs.): ")

        # Do not allow a sale quantity greater than the available stock.
        while True:
            quantity_sold = get_non_negative_integer("Quantity sold: ")
            if quantity_sold <= stock:
                break
            print(f"Only {stock} unit(s) are available. Enter a smaller quantity.")

        sale_amount = unit_price * quantity_sold
        remaining_stock = stock - quantity_sold
        total_revenue += sale_amount

        print("\nMedicine Sale Details")
        print(f"Medicine              : {medicine_name}")
        print(f"Quantity sold         : {quantity_sold}")
        print(f"Sale amount           : Rs. {sale_amount:,.2f}")
        print(f"Remaining stock       : {remaining_stock}")

        if remaining_stock < 10:
            print("LOW-STOCK WARNING: This medicine needs restocking.")
            restock_count += 1
        else:
            print("Stock status          : Sufficient")

    print("\n" + "=" * 48)
    print("              DAILY PHARMACY REPORT")
    print("=" * 48)
    print(f"Medicines processed   : {medicine_count}")
    print(f"Total revenue         : Rs. {total_revenue:,.2f}")
    print(f"Medicines needing restock: {restock_count}")
    print("=" * 48)


if __name__ == "__main__":
    main()
