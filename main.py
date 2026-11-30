# Version5 functions

hotel_name = "Starshine Hotel"

# Room Rates per Night
RATE_STANDARD = 5500.00
RATE_DELUXE = 7500.00
RATE_SUITE = 12000.00
TAX_RATE = 0.16  # 16% tax rate

room_names = ["Standard Room", "Deluxe Room", "Executive Suite"]
room_rates = [RATE_STANDARD, RATE_DELUXE, RATE_SUITE]

def display_welcome():
    print("====================================")
    print(f"   WELCOME TO {hotel_name.upper()}   ")
    print("====================================\n")

def display_menu():
    print("\n===== MAIN MENU =====")
    print("1. Book Room")
    print("2. View Rooms")
    print("3. Exit")
def show_rooms():
    print("\n--- Select Room Category ---")
    for i in range(3):
        print(f"{i + 1}. {room_names[i]} (Ksh {room_rates[i]:.2f}/night)")

def get_room_details(room_choice):
    if room_choice == "1":
        return "Standard Room", RATE_STANDARD
    elif room_choice == "2":
        return "Deluxe Room", RATE_DELUXE
    elif room_choice == "3":
        return "Executive Suite", RATE_SUITE
    else:
        return "Unknown", 0.00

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

def book_room():
    guest_name = input("Enter Guest Full Name: ")

    show_rooms()
    room_choice = input("Enter room choice (1, 2, or 3): ")
    selected_room, nightly_rate = get_room_details(room_choice)

    if nightly_rate == 0:
        print("\nInvalid choice selected. Please try again.")
        return 0.0

    nights_stayed = int(input("Enter number of nights to stay: "))
    if nights_stayed <= 0:
        print("\nError: Stay duration must be at least 1 night.")
        return 0.0

    subtotal, discount_amount, tax, total_bill = calculate_bill(
        nightly_rate, nights_stayed)
    print_receipt(guest_name, selected_room, nightly_rate, nights_stayed,
                  subtotal, discount_amount, tax, total_bill)
    return total_bill

def show_summary(bookings_made, total_revenue):
    print(f"\nBookings made: {bookings_made}")
    print(f"Total revenue: Ksh {total_revenue:.2f}")
    print("Thank you for using the system. Goodbye!")

def main():
    total_revenue = 0.0
    bookings_made = 0

    display_welcome()

    while True:
        display_menu()
        menu_choice = input("Choose an option (1-3): ")

        if menu_choice == "1":
            bill = book_room()
            if bill > 0:
                total_revenue += bill
                bookings_made += 1
        elif menu_choice == "2":
            show_rooms()
        elif menu_choice == "3":
            show_summary(bookings_made, total_revenue)
            break
        else:
            print("\nInvalid menu choice. Please enter 1, 2 or 3.")


main()





    

