import math
from datetime import datetime


# Utility Functions

def format_line(name, qty, price):
    total = qty * price
    return f"{name:<20}{qty:>5}{price:>10.2f}{total:>12.2f}"


def line_total(price, qty):
    return price * qty


def tiered_discount_rate(subtotal):
    if subtotal >= 5000:
        return 0.10
    elif subtotal >= 2000:
        return 0.05
    else:
        return 0.0


def calculate_gst(amount):
    return amount * 0.18


# Inventory

inventory = {
    "P101": {"name": "Rice 5kg", "price": 320.0, "stock": 20, "category": "Grocery"},
    "P102": {"name": "Olive Oil", "price": 650.0, "stock": 10, "category": "Grocery"},
    "P201": {"name": "Headphones", "price": 1499.0, "stock": 5, "category": "Electronics"},
    "P202": {"name": "USB Cable", "price": 199.0, "stock": 40, "category": "Electronics"},
    "P301": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"}
}

promo_categories = {"Electronics", "Clothing"}

cart = []
purchased_categories = set()


# Show Inventory

def show_inventory():
    print("\n--------------- INVENTORY ---------------")
    print(f"{'Code':<10}{'Name':<18}{'Price':>10}{'Stock':>8}  Category")

    for code, item in inventory.items():
        print(
            f"{code:<10}{item['name']:<18}"
            f"{item['price']:>10.2f}{item['stock']:>8}"
            f"  {item['category']}"
        )


# Add Product to Cart

def add_to_cart():
    code = input("\nEnter Product Code: ").strip().upper()

    if code not in inventory:
        print("Invalid product code.")
        return

    try:
        qty = int(input("Enter Quantity: "))
    except ValueError:
        print("Quantity must be a number.")
        return

    if qty <= 0:
        print("Quantity must be greater than zero.")
        return

    if qty > inventory[code]["stock"]:
        print("Insufficient stock.")
        print("Available stock:", inventory[code]["stock"])
        return

    inventory[code]["stock"] -= qty

    cart.append({
        "code": code,
        "qty": qty
    })

    purchased_categories.add(inventory[code]["category"])

    print("Product successfully added to cart.")


# Print Invoice

def print_invoice():

    if not cart:
        print("\nCart is empty.")
        return

    print("\n" + "=" * 55)
    print("                 RETAIL INVOICE")
    print("=" * 55)

    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    print("-" * 55)

    print(f"{'Item':<20}{'Qty':>5}{'Price':>12}{'Total':>12}")

    subtotal = 0

    for entry in cart:

        item = inventory[entry["code"]]

        print(
            format_line(
                item["name"],
                entry["qty"],
                item["price"]
            )
        )

        subtotal += line_total(
            item["price"],
            entry["qty"]
        )

    rate = tiered_discount_rate(subtotal)

    discount = subtotal * rate

    taxable = subtotal - discount

    gst = calculate_gst(taxable)

    grand_total = math.ceil(taxable + gst)

    print("-" * 55)

    print(f"{'Subtotal':<43}{subtotal:>12.2f}")

    print(f"{'Discount':<43}{-discount:>12.2f}")

    print(f"{'GST (18%)':<43}{gst:>12.2f}")

    print(f"{'GRAND TOTAL':<43}{grand_total:>12.2f}")

    print("-" * 55)

    print("\nCategories Purchased:")
    print(", ".join(sorted(purchased_categories)))

    print("\nPromo Categories Hit:")
    print(", ".join(sorted(purchased_categories & promo_categories)) or "None")

    print("\nPromo Not Yet Bought:")
    print(", ".join(sorted(promo_categories - purchased_categories)) or "None")

    print("\nThank you for shopping!")

    print("=" * 55)


# Main Menu

while True:

    print("\n========== RETAIL BILLING SYSTEM ==========")

    print("1. Show Inventory")
    print("2. Add to Cart")
    print("3. Checkout")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        show_inventory()

    elif choice == "2":
        add_to_cart()

    elif choice == "3":
        print_invoice()

    elif choice == "0":
        print("Thank you! Visit Again.")
        break

    else:
        print("Invalid choice. Please try again.")