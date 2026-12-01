from modules.config import TAX_RATE

def get_discount_rate(nights):
    discount_rate = 0.0
    if nights >= 7:
        discount_rate = 0.15  # 15% discount for 7+ nights
        print("\n>> Long-stay discount applied (15%)!")
    elif nights >= 4:
        discount_rate = 0.05  # 5% discount for 4-6 nights
        print("\n>> Extended-stay discount applied (5%)!")
    return discount_rate    


def calculate_bill(nightly_rate, nights):
    subtotal = nightly_rate * nights
    discount_amount = subtotal * get_discount_rate(nights)
    taxable_amount = subtotal - discount_amount
    tax = taxable_amount * TAX_RATE
    total_bill = taxable_amount + tax
    return subtotal, discount_amount, tax, total_bill

def print_receipt(guest_name, selected_room, nightly_rate, nights_stayed, 
                  subtotal, discount_amount, tax, total_bill):
    print("\n" + "="*40)
    print("          BOOKING CONFIRMATION          ")
    print("="*40)
    print(f"Guest Name:     {guest_name}")
    print(f"Room Selected:  {selected_room}")
    print(f"Rate per Night: Ksh{nightly_rate:8.2f}")
    print(f"Duration:       {nights_stayed} night(s)")
    print("-" * 40)
    print(f"Base Cost:      Ksh{subtotal:8.2f}")
    if discount_amount > 0:
        print(f"Discount:      -Ksh{discount_amount:8.2f}")
    print(f"Tax (16%):      Ksh{tax:8.2f}")
    print(f"Final Total:    Ksh{total_bill:8.2f}")
    print("="*40)
