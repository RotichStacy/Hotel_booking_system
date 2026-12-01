import json
import os

from modules.config import RATE_STANDARD, RATE_DELUXE, RATE_SUITE, DATA_FILE

rooms = [
    {"number": 101, "type": "Standard Room", "rate": RATE_STANDARD, "available": True},
    {"number": 102, "type": "Deluxe Room", "rate": RATE_DELUXE, "available": True},
    {"number": 103, "type": "Executive Suite", "rate": RATE_SUITE, "available": True},
]

bookings = []

def save_data():
    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, "w") as file:
            json.dump({"rooms": rooms, "bookings": bookings}, file, indent=4)
    except OSError:
        print("Warning: could not save data to file.")


def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
        loaded_rooms = data["rooms"]
        loaded_bookings = data["bookings"]
        rooms[:] = loaded_rooms
        bookings[:] = loaded_bookings
        print("Saved data loaded.")
    except FileNotFoundError:
        print("No saved data found. Starting fresh.")
    except (json.JSONDecodeError, KeyError):
        print("Data file is damaged. Starting fresh.")