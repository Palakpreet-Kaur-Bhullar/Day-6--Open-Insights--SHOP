"""
shop.py — a tiny e-commerce checkout system.

This is the single codebase used for the entire Day 6 QA lab.
Every testing technique (unit tests, edge cases, boundaries, fixtures,
parametrized tests, mocks, integration tests, coverage, and the bug review)
is practised against the functions in this file.

A buggy function (total_with_tax) is added during Lab 7 on purpose.
"""


def apply_discount(price, percent):
    """Return price reduced by percent (0-100)."""
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return price - (price * percent / 100)


def bulk_price(unit_price, quantity):
    """10% off the total when quantity is more than 10 units."""
    total = unit_price * quantity
    if quantity > 10:
        return total * 0.9
    return total


def calculate_cart_total(items):
    """Sum price * quantity for each item.

    items: list of dicts like {"price": 10, "quantity": 2}
    """
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total


def charge_payment(amount, payment_gateway):
    """Charge the amount via an injected payment gateway."""
    result = payment_gateway.charge(amount)
    return result["status"] == "success"


def place_order(items, payment_gateway, discount_percent=0):
    """Full checkout flow: total the cart, apply a discount, charge, return a receipt."""
    subtotal = calculate_cart_total(items)
    total = apply_discount(subtotal, discount_percent)
    paid = charge_payment(total, payment_gateway)
    if not paid:
        raise RuntimeError("payment failed")
    return {"total": total, "paid": paid, "item_count": len(items)}
