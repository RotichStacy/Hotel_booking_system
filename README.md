# Starshine Hotel Room Booking System

A Python command-line application for managing hotel room bookings.
It was built step by step over the semester as an individual project.

# Problem it solves
Booking rooms by hand is slow and leads to double bookings and billing
mistakes. This program lets a receptionist manage rooms and bookings from
one menu and keeps the records between sessions.

# Features:
- Book a room for a guest
- View all rooms and whether each is available or booked
- View all bookings
- Search for a booking by guest name
- Check a guest out and free the room
- Automatic bill with tax (16%) and long-stay discounts
  (5% for 4 to 6 nights, 15% for 7 or more nights)
- Data saved to a file and loaded when the program starts
- Input validation and error handling
# Requirements
- Python 3.10 or newer (built with Python 3.14)
- No extra libraries are needed
# How to run
1. Open a terminal in the project folder (the one containing `main.py`).
2. Run: At the top right corner an inverted triangle button is used to run
## How to use
Choose an option from the menu by typing its number and pressing Enter.
Follow the prompts for guest name, room number and number of nights.

# Project structure
    main.py                  Menu and main program loop
    modules/
        config.py            Settings: hotel name, rates, tax, data file
        storage.py           Rooms and bookings data, save and load
        validation.py        Input checking (get_int, get_text)
        billing.py           Discount, bill calculation and receipt
        rooms.py             Show and find rooms
        bookings.py          Book, view, search and check out
    data/                    Saved data (hotel_data.json is created here)
    versions/versions                Version 1 to 9 showing development history
    screenshots/             Evidence of the running application
    testing/                 Test results

# Development history
The `versions/versions` folder and the Git commit history show how my program
grew from a basic script (Version 1) to the final modular application
(Version 9). See `dev_log.md` for the development log.

# Author
ROTICH STACY JERONO
202608298
