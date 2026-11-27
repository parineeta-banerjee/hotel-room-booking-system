"""
Hotel Room Booking System
A beginner-friendly console project using dictionaries, lists, functions,
input validation, and file handling.

Run: python3 main.py
"""

import os

# The assignment's fixed room catalogue.
ROOMS = {
    "101": {"type": "Single", "rate": 2000},
    "102": {"type": "Double", "rate": 3500},
    "201": {"type": "Suite", "rate": 6000},
}

GST_RATE = 0.12
MIN_NIGHTS = 1
MAX_NIGHTS = 30
DATA_FILE = "bookings.txt"


def load_bookings(file_path=DATA_FILE):
    """Read saved bookings from a text file and return a dictionary."""
    bookings = {}

    if not os.path.exists(file_path):
        return bookings

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if not line:
                    continue

                # Each saved line has this format: room|guest|nights
                parts = line.split("|")
                if len(parts) != 3:
                    print(f"Warning: Skipping invalid record on line {line_number}.")
                    continue

                room_number, guest_name, nights_text = parts
                guest_name = guest_name.strip()

                try:
                    nights = int(nights_text)
                except ValueError:
                    print(f"Warning: Invalid number of nights on line {line_number}.")
                    continue

                if (
                    room_number not in ROOMS
                    or not guest_name
                    or not MIN_NIGHTS <= nights <= MAX_NIGHTS
                    or room_number in bookings
                ):
                    print(f"Warning: Skipping invalid booking on line {line_number}.")
                    continue

                bookings[room_number] = {
                    "guest": guest_name,
                    "nights": nights,
                }

    except OSError as error:
        print(f"Could not read {file_path}: {error}")

    return bookings


def save_bookings(bookings, file_path=DATA_FILE):
    """Save all current bookings to the text file."""
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            for room_number in sorted(bookings):
                booking = bookings[room_number]
                guest_name = booking["guest"].replace("|", " ")
                file.write(f"{room_number}|{guest_name}|{booking['nights']}\n")
        return True
    except OSError as error:
        print(f"Error: Could not save bookings: {error}")
        return False


def calculate_bill(room_number, nights):
    """Return the bill amounts as a dictionary."""
    rate = ROOMS[room_number]["rate"]
    room_charge = rate * nights
    gst_amount = round(room_charge * GST_RATE)
    total_amount = room_charge + gst_amount

    return {
        "room_charge": room_charge,
        "gst": gst_amount,
        "total": total_amount,
    }


def create_booking(bookings, room_number, guest_name, nights):
    """Add a booking if all details are valid and the room is free."""
    if room_number not in ROOMS:
        return False, "Invalid room number."

    if room_number in bookings:
        return False, f"Room {room_number} is already booked. Please choose another room."

    guest_name = guest_name.strip()
    if not guest_name:
        return False, "Guest name cannot be empty."

    if not isinstance(nights, int) or not MIN_NIGHTS <= nights <= MAX_NIGHTS:
        return False, f"Number of nights must be between {MIN_NIGHTS} and {MAX_NIGHTS}."

    bookings[room_number] = {
        "guest": guest_name,
        "nights": nights,
    }
    return True, "Booking created successfully."


def cancel_booking(bookings, room_number):
    """Remove a booking. The room becomes available again."""
    if room_number not in ROOMS:
        return False, "Invalid room number."

    if room_number not in bookings:
        return False, f"Room {room_number} is not currently booked."

    guest_name = bookings[room_number]["guest"]
    del bookings[room_number]
    return True, f"Booking for {guest_name} in Room {room_number} has been cancelled."


def display_bill(room_number, guest_name, nights):
    """Print a neatly formatted bill."""
    bill = calculate_bill(room_number, nights)

    print("\n" + "-" * 42)
    print("                 HOTEL BILL")
    print("-" * 42)
    print(f"Guest name       : {guest_name}")
    print(f"Room number      : {room_number}")
    print(f"Room type        : {ROOMS[room_number]['type']}")
    print(f"Number of nights : {nights}")
    print(f"Rate per night   : Rs. {ROOMS[room_number]['rate']}")
    print(f"Room charge      : Rs. {bill['room_charge']}")
    print(f"GST (12%)        : Rs. {bill['gst']}")
    print("-" * 42)
    print(f"TOTAL AMOUNT     : Rs. {bill['total']}")
    print("-" * 42)


def view_rooms(bookings):
    """Display all rooms and their current availability."""
    print("\n" + "=" * 58)
    print("                    ROOM DETAILS")
    print("=" * 58)
    print(f"{'Room':<10}{'Type':<15}{'Rate/Night':<17}{'Status'}")
    print("-" * 58)

    for room_number, details in ROOMS.items():
        status = "Booked" if room_number in bookings else "Available"
        print(
            f"{room_number:<10}{details['type']:<15}"
            f"Rs. {details['rate']:<12}{status}"
        )

    print("=" * 58)


def get_room_number():
    """Ask for a room number and validate it."""
    room_number = input("Enter room number (101/102/201): ").strip()
    if room_number not in ROOMS:
        print("Invalid room number. Please select 101, 102, or 201.")
        return None
    return room_number


def get_nights():
    """Ask for the number of nights and validate the range."""
    value = input(f"Enter number of nights ({MIN_NIGHTS}-{MAX_NIGHTS}): ").strip()

    try:
        nights = int(value)
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return None

    if not MIN_NIGHTS <= nights <= MAX_NIGHTS:
        print(f"Number of nights must be between {MIN_NIGHTS} and {MAX_NIGHTS}.")
        return None

    return nights


def book_room(bookings):
    """Collect details, create a booking, save it, and print its bill."""
    print("\n--- BOOK A ROOM ---")
    room_number = get_room_number()
    if room_number is None:
        return

    if room_number in bookings:
        print(f"Room {room_number} is already booked by {bookings[room_number]['guest']}.")
        print("Please choose another room.")
        return

    guest_name = input("Enter guest name: ").strip()
    if not guest_name:
        print("Guest name cannot be empty.")
        return
    if "|" in guest_name:
        print("Please do not use the | character in the guest name.")
        return

    nights = get_nights()
    if nights is None:
        return

    success, message = create_booking(bookings, room_number, guest_name, nights)
    print(message)

    if success:
        if save_bookings(bookings):
            print(f"Room {room_number} booked for {guest_name} | {nights} night(s)")
            display_bill(room_number, guest_name, nights)
        else:
            # Roll back the in-memory booking if it could not be saved.
            del bookings[room_number]
            print("Booking was not kept because it could not be saved.")


def generate_bill(bookings):
    """Find an existing booking and print its bill again."""
    print("\n--- GENERATE / VIEW BILL ---")
    room_number = get_room_number()
    if room_number is None:
        return

    if room_number not in bookings:
        print(f"No booking found for Room {room_number}.")
        return

    booking = bookings[room_number]
    display_bill(room_number, booking["guest"], booking["nights"])


def cancel_room(bookings):
    """Cancel an existing booking and save the updated records."""
    print("\n--- CANCEL A BOOKING ---")
    room_number = get_room_number()
    if room_number is None:
        return

    if room_number not in bookings:
        print(f"Room {room_number} is not currently booked.")
        return

    old_booking = bookings[room_number].copy()
    success, message = cancel_booking(bookings, room_number)
    if success:
        if save_bookings(bookings):
            print(message)
            print(f"Room {room_number} is now available.")
        else:
            # Restore the booking in memory if the file could not be updated.
            bookings[room_number] = old_booking
            print("Cancellation was not completed because it could not be saved.")


def show_menu():
    """Print the main menu."""
    print("\n" + "=" * 42)
    print("       HOTEL ROOM BOOKING SYSTEM")
    print("=" * 42)
    print("1. View available rooms")
    print("2. Book a room")
    print("3. Generate / view bill")
    print("4. Cancel a booking")
    print("5. Exit")
    print("=" * 42)


def main():
    """Start and control the application."""
    print("Welcome to the Hotel Room Booking System!")
    bookings = load_bookings()

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            view_rooms(bookings)
        elif choice == "2":
            book_room(bookings)
        elif choice == "3":
            generate_bill(bookings)
        elif choice == "4":
            cancel_room(bookings)
        elif choice == "5":
            print("Thank you for using the Hotel Room Booking System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
