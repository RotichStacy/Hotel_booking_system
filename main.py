from modules.config import HOTEL_NAME
from modules.storage import load_data, save_data
from modules.rooms import show_rooms
from modules.bookings import book_room, view_bookings, search_booking, check_out

def display_welcome():
    print("====================================")
    print(f"   WELCOME TO {HOTEL_NAME.upper()}   ")
    print("====================================\n")

def display_menu():
    print("\n===== MAIN MENU =====")
    print("1. Book Room")
    print("2. View Rooms")
    print("3. View Bookings")
    print("4. Search Booking")
    print("5. Check Out")
    print("6. Exit")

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

if __name__ == "__main__":
    main()





    

