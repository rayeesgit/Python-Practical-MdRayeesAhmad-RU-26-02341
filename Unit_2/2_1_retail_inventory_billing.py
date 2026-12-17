# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question Number: 2.1 - Modular Retail Inventory & Billing System

import math
from datetime import datetime
import billing_utils


def display_inventory(inventory: dict) -> None:
    print(f"\n{'Code':<8}{'Product':<22}{'Category':<14}{'Price':>10}{'Stock':>8}")
    print("-" * 62)
    for code, info in inventory.items():
        print(
            f"{code:<8}{info['name']:<22}{info['category']:<14}"
            f"{info['price']:>10.2f}{info['stock']:>8}"
        )


def main() -> None:
    inventory = {
        "P101": {"name": "Wireless Mouse", "category": "Electronics", "price": 650.0, "stock": 20},
        "P102": {"name": "Mechanical Keyboard", "category": "Electronics", "price": 2400.0, "stock": 10},
        "P201": {"name": "Notebook Pack (5)", "category": "Stationery", "price": 280.0, "stock": 35},
        "P202": {"name": "Scientific Calculator", "category": "Stationery", "price": 950.0, "stock": 15},
        "P301": {"name": "USB-C Hub", "category": "Accessories", "price": 1200.0, "stock": 12},
        "P302": {"name": "Laptop Stand", "category": "Accessories", "price": 850.0, "stock": 18},
    }
    promotional_items = {"P102", "P202", "P301"}
    cart: list[dict] = []

    print(f"Welcome to RISU Smart Retail (Session: {datetime.now().strftime('%d %b %Y')})")
    print(f"Promotional Item Codes Today: {', '.join(sorted(promotional_items))}")

    while True:
        display_inventory(inventory)
        code = input("\nEnter product code to add (or 'DONE' to checkout): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("Invalid product code. Try again.")
            continue

        try:
            qty = int(input(f"Enter quantity for {inventory[code]['name']}: ").strip())
        except ValueError:
            print("Quantity must be an integer.")
            continue

        if qty <= 0 or qty > inventory[code]["stock"]:
            print(f"Invalid quantity. Available stock: {inventory[code]['stock']}")
            continue

        inventory[code]["stock"] -= qty
        cart.append({
            "code": code,
            "name": inventory[code]["name"],
            "price": inventory[code]["price"],
            "qty": qty,
        })
        print(f"Added {qty} x {inventory[code]['name']} to cart.")

    if not cart:
        print("Cart is empty. No invoice generated.")
        return

    invoice_text = billing_utils.format_invoice(cart, inventory, promotional_items)
    print("\n" + invoice_text)
    approx_items_value = math.fsum(item["price"] * item["qty"] for item in cart)
    print(f"Audit Check (math.fsum of cart): Rs. {approx_items_value:.2f}")


if __name__ == "__main__":
    main()
