# QA Lab — shop.py

A tiny e-commerce checkout system used for the Day 6 Test Generation & QA Automation lab.

## Setup

1. Open this folder in VS Code.
2. Install pytest:

       pip install -r requirements.txt

3. Confirm it works:

       pytest --version

4. Launch Claude Code from inside this folder:

       claude

## The code

`shop.py` contains five functions:

- apply_discount(price, percent)
- bulk_price(unit_price, quantity)
- calculate_cart_total(items)
- charge_payment(amount, payment_gateway)   <- external dependency (mock this)
- place_order(items, payment_gateway, discount_percent)   <- the full flow

You will write all your tests in a new file, test_shop.py, as you work through the labs.
