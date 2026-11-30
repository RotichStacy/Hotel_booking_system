# Version8 File Handling

import json

hotel_name = "Starshine Hotel"

# Room Rates per Night
RATE_STANDARD = 5500.00
RATE_DELUXE = 7500.00
RATE_SUITE = 12000.00
TAX_RATE = 0.16  # 16% tax rate
DATA_FILE = "hotel_data.json"

rooms = [
    {"number": 101, "type": "Standard Room", "rate": RATE_STANDARD, "available": True},
    {"number": 102, "type": "Deluxe Room", "rate": RATE_DELUXE, "available": True},
    {"number": 103, "type": "Executive Suite", "rate": RATE_SUITE, "available": True},
]

bookings = []

def get_int(prompt, minimum=1, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum or (maximum is not None and value > maximum):
                print("Value out of range. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")

def save_data():
    try:
        with open(DATA_FILE, "w") as file:
            json.dump({"rooms": rooms, "bookings": bookings}, file, indent=4)
    except OSError:
        print("Warning: could not save data to file.")

def load_data():
    global rooms, bookings
    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
        rooms = data["rooms"]
        bookings = data["bookings"]
        print("Saved data loaded.")
    except FileNotFoundError:
        print("No saved data found. Starting fresh.")
    except (json.JSONDecodeError, KeyError):
        print("Data file is damaged. Starting fresh.")

def display_welcome():
    print("====================================")
    print(f"   WELCOME TO {hotel_name.upper()}   ")
    print("====================================\n")

def display_menu():
    print("\n===== MAIN MENU =====")
    print("1. Book Room")
    print("2. View Rooms")
    print("3. View Bookings")
    print("4. Search Booking")
    print("5. Check Out")
    print("6. Exit")

def show_rooms(only_available=False):
    print("\n--- Rooms ---")
    for room in rooms:
        if only_available and not room["available"]:
            continue
        status = "Available" if room["available"] else "Booked"
        print(f"Room {room['number']} | {room['type']} | "
              f"Ksh {room['rate']:,.2f}/night | {status}")
        
def find_room(number):
    for room in rooms:
        if room["number"] == number:
            return room
    return None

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
    guest_name = get_text("Enter Guest Full Name: ")

    show_rooms(only_available=True)
    room_number = get_int("Enter room number: ")
    room = find_room(room_number)

    if room is None:
        print("\nRoom not found. Please try again.")
        return 0.0
    if not room["available"]:
        print("\nSorry, that room is already booked.")
        return 0.0

    nights_stayed = get_int("Enter number of nights to stay (1-30): ", 1, 30)

    subtotal, discount_amount, tax, total_bill = calculate_bill(
        room["rate"], nights_stayed)
    print_receipt(guest_name, room["type"], room["rate"], nights_stayed,
                  subtotal, discount_amount, tax, total_bill)

    room["available"] = False
    bookings.append({
        "guest": guest_name,
        "room": room_number,
        "nights": nights_stayed,
        "total": total_bill,
        "status": "active"
    })
    return total_bill

def view_bookings():
    print("\n--- All Bookings ---")
    if len(bookings) == 0:
        print("No bookings yet.")
        return
    for b in bookings:
        print(f"Room {b['room']} | {b['guest']} | {b['nights']} night(s) | "
              f"Ksh {b['total']:,.2f} | {b['status']}")


def search_booking():
    term = get_text("Enter guest name to search: ").lower()
    found = False
    for b in bookings:
        if term in b["guest"].lower():
            print(f"Room {b['room']} | {b['guest']} | {b['nights']} night(s) | "
                  f"{b['status']}")
            found = True
    if not found:
        print("No matching booking found.")


def check_out():
    room_number = get_int("Enter room number to check out: ")
    for b in bookings:
        if b["room"] == room_number and b["status"] == "active":
            b["status"] = "completed"
            find_room(room_number)["available"] = True
            print(f"\n{b['guest']} has checked out. "
                  f"Room {room_number} is now available.")
            return
    print("\nNo active booking found for that room.")

def show_summary(bookings_made, total_revenue):
    print(f"\nBookings made: {bookings_made}")
    print(f"Total revenue: Ksh {total_revenue:.2f}")
    print("Thank you for using the system. Goodbye!")

def main():
    total_revenue = 0.0
    bookings_made = 0

    display_welcome()
    load_data()

    while True:
        display_menu()
        menu_choice = input("Choose an option (1-6): ")

        if menu_choice == "1":
            bill = book_room()
            if bill > 0:
                total_revenue += bill
                bookings_made += 1
                save_data()
        elif menu_choice == "2":
            show_rooms()
        elif menu_choice == "3":
            view_bookings()
        elif menu_choice == "4":
            search_booking()
        elif menu_choice == "5":
            check_out()
            save_data()
        elif menu_choice == "6":
            save_data()
            show_summary(bookings_made, total_revenue)
            break
        else:
            print("\nInvalid menu choice. Please enter a number from 1 to 6.")

main()





    

