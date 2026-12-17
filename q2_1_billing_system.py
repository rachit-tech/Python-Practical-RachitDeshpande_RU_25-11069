# Name: Rachit | Roll No: <YourRollNo> | Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System
import math
import datetime
import billing_utils as bu

def show_inventory(inv):
    print(f"\n{'Code':<7}{'Item':<16}{'Category':<13}{'Price':>8}{'Stock':>7}")
    for code, d in inv.items():
        print(f"{code:<7}{d['name']:<16}{d['category']:<13}{d['price']:>8.2f}{d['stock']:>7}")

def show_cart(inv, cart):
    if not cart:
        print("Cart is empty.")
        return
    for it in cart:
        d = inv[it["code"]]
        print(f"  {it['code']} {d['name']:<16} x{it['qty']:<3} = {d['price'] * it['qty']:.2f}")

def checkout(inv, cart):
    if not cart:
        print("Cart is empty.")
        return
    subtotal = sum(inv[i["code"]]["price"] * i["qty"] for i in cart)
    cart_codes = {i["code"] for i in cart}
    purchased_categories = {inv[c]["category"] for c in cart_codes}   # set of unique categories
    promo_in_cart = cart_codes & bu.PROMO_ITEMS
    promo_missed = bu.PROMO_ITEMS - cart_codes
    promo_discount = sum(inv[i["code"]]["price"] * i["qty"] * 0.05
                         for i in cart if i["code"] in promo_in_cart)
    tier_rate = bu.tiered_discount_rate(subtotal)
    tier_discount = subtotal * tier_rate
    taxable = subtotal - tier_discount - promo_discount
    gst = taxable * bu.GST_RATE
    payable = math.ceil(taxable + gst)          # round up to next rupee

    print("\n" + "=" * 44)
    print("            INVOICE")
    print("Date:", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("=" * 44)
    show_cart(inv, cart)
    print("-" * 44)
    print(f"Subtotal                : {subtotal:10.2f}")
    print(f"Tier discount ({tier_rate*100:.0f}%)      : -{tier_discount:9.2f}")
    print(f"Promo discount (5%)     : -{promo_discount:9.2f}")
    print(f"GST (18%)               : {gst:10.2f}")
    print(f"Payable (rounded up)    : {payable:10d}")
    print("-" * 44)
    print("Categories purchased    :", sorted(purchased_categories))
    print("Promo items bought      :", sorted(promo_in_cart) or "none")
    print("Promo items not bought  :", sorted(promo_missed) or "none")
    for i in cart:
        inv[i["code"]]["stock"] -= i["qty"]
    cart.clear()

def main():
    inv, cart = bu.get_inventory(), []
    while True:
        print("\n1.Inventory  2.Add to cart  3.View cart  4.Checkout  0.Exit")
        ch = input("Choose: ").strip()
        if ch == "1":
            show_inventory(inv)
        elif ch == "2":
            code = input("Product code: ").strip().upper()
            try:
                qty = int(input("Quantity: "))
            except ValueError:
                print("Enter a valid quantity.")
                continue
            print(bu.add_to_cart(inv, cart, code, qty))
        elif ch == "3":
            show_cart(inv, cart)
        elif ch == "4":
            checkout(inv, cart)
        elif ch == "0":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
