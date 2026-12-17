# Name: Rachit | Roll No: <YourRollNo> | Unit: 2 | Question: 2.1 (helper module)
GST_RATE = 0.18
PROMO_ITEMS = {"P103", "P105"}          # promotional item codes

def get_inventory():
    return {
        "P101": {"name": "Notebook",      "price": 60.0,   "stock": 50, "category": "Stationery"},
        "P102": {"name": "Pen Pack",      "price": 120.0,  "stock": 30, "category": "Stationery"},
        "P103": {"name": "Rice 5kg",      "price": 450.0,  "stock": 20, "category": "Grocery"},
        "P104": {"name": "Headphones",    "price": 1500.0, "stock": 10, "category": "Electronics"},
        "P105": {"name": "Cooking Oil 1L","price": 180.0,  "stock": 25, "category": "Grocery"},
        "P106": {"name": "USB Cable",     "price": 250.0,  "stock": 40, "category": "Electronics"},
    }

def add_to_cart(inventory, cart, code, qty):
    if code not in inventory:
        return "Unknown product code."
    if qty <= 0:
        return "Quantity must be positive."
    in_cart = sum(i["qty"] for i in cart if i["code"] == code)
    if in_cart + qty > inventory[code]["stock"]:
        return "Insufficient stock."
    cart.append({"code": code, "qty": qty})
    return f"Added {qty} x {inventory[code]['name']}."

def tiered_discount_rate(subtotal):
    if subtotal >= 5000: return 0.10
    if subtotal >= 2000: return 0.05
    return 0.0
