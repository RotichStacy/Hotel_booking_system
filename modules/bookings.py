from modules.storage import bookings
from modules.validation import get_int, get_text
from modules.rooms import show_rooms, find_room
from modules.billing import calculate_bill, print_receipt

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
