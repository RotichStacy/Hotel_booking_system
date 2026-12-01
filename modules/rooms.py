from modules.storage import rooms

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
