# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 2 - Python Collections, Modules & Functions
# Question Number: 2.1 - Custom Helper Module (billing_utils.py)

import math
from datetime import datetime


GST_RATE = 0.18  # 18% standard GST


def calculate_discount(subtotal: float) -> tuple[float, float]:
    """Return (discount_rate, discount_amount) using tiered rules."""
    if subtotal >= 5000:
        rate = 0.15
    elif subtotal >= 2000:
        rate = 0.10
    elif subtotal >= 1000:
        rate = 0.05
    else:
        rate = 0.0
    return rate, round(subtotal * rate, 2)


def calculate_gst(taxable_amount: float, rate: float = GST_RATE) -> float:
    return round(taxable_amount * rate, 2)


def format_invoice(cart: list[dict], inventory: dict, promo_items: set[str]) -> str:
    subtotal = sum(item["price"] * item["qty"] for item in cart)
    disc_rate, disc_amt = calculate_discount(subtotal)
    taxable = subtotal - disc_amt
    gst_amt = calculate_gst(taxable)
    grand_total = math.ceil(taxable + gst_amt)

    purchased_categories = {inventory[item["code"]]["category"] for item in cart}
    purchased_codes = {item["code"] for item in cart}
    promo_matched = purchased_codes & promo_items
    promo_missed = promo_items - purchased_codes

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "=" * 56,
        "             RISU SMART RETAIL INVOICE",
        f"Timestamp: {timestamp}",
        "=" * 56,
        f"{'Code':<8}{'Item':<20}{'Qty':>5}{'Price':>10}{'Total':>11}",
        "-" * 56,
    ]
    for item in cart:
        line_total = item["price"] * item["qty"]
        lines.append(
            f"{item['code']:<8}{item['name']:<20}{item['qty']:>5}"
            f"{item['price']:>10.2f}{line_total:>11.2f}"
        )

    lines.extend([
        "-" * 56,
        f"{'Subtotal':<43}Rs. {subtotal:>8.2f}",
        f"{f'Discount ({int(disc_rate * 100)}%)':<43}Rs. -{disc_amt:>7.2f}",
        f"{'Taxable Amount':<43}Rs. {taxable:>8.2f}",
        f"{f'GST ({int(GST_RATE * 100)}%)':<43}Rs. {gst_amt:>8.2f}",
        f"{'Grand Total (Rounded Up)':<43}Rs. {grand_total:>8.2f}",
        "=" * 56,
        f"Purchased Categories : {', '.join(sorted(purchased_categories))}",
        f"Promo Items Bought   : {', '.join(sorted(promo_matched)) if promo_matched else 'None'}",
        f"Missed Promo Codes   : {', '.join(sorted(promo_missed)) if promo_missed else 'None'}",
        "=" * 56,
    ])
    return "\n".join(lines)
