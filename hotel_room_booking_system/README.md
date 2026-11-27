# Hotel Room Booking System (Python Console Project)

## 1. Project overview

This project is a console-based Hotel Room Booking System made with Python 3.
It lets a user view rooms, book a room, generate a bill, cancel a booking,
and save booking records in `bookings.txt`.

## 2. Room and billing rules

| Room number | Room type | Price per night |
|---|---|---:|
| 101 | Single | Rs. 2,000 |
| 102 | Double | Rs. 3,500 |
| 201 | Suite | Rs. 6,000 |

- GST: 12%
- Minimum stay: 1 night
- Maximum stay: 30 nights
- A room cannot be booked by two guests at the same time.

Bill formula:

- Room charge = price per night × number of nights
- GST = room charge × 12%
- Total bill = room charge + GST

## 3. Files

- `main.py` — complete application.
- `bookings.txt` — booking records, created automatically after the first successful booking.
- `test_hotel_booking.py` — automated tests.
- `requirements.txt` — dependency list (no external packages are needed).

## 4. Requirements

- Python 3.8 or newer.
- No third-party Python libraries are required.

Check Python on macOS:

```bash
python3 --version
```

## 5. Run the project

1. Extract the ZIP file.
2. Open the `hotel_room_booking_system` folder in VS Code.
3. Open the VS Code terminal: **Terminal → New Terminal**.
4. Run:

```bash
python3 main.py
```

The program creates `bookings.txt` in the current working folder when a booking is saved.
Keep this file in the project folder so bookings remain available next time.

## 6. Menu

1. View available rooms
2. Book a room
3. Generate / view bill
4. Cancel a booking
5. Exit

A bill is printed immediately after a successful booking. Menu option 3 can print it again later.

## 7. Example run: normal booking

```text
Welcome to the Hotel Room Booking System!

==========================================
       HOTEL ROOM BOOKING SYSTEM
==========================================
1. View available rooms
2. Book a room
3. Generate / view bill
4. Cancel a booking
5. Exit
==========================================
Enter your choice (1-5): 2

--- BOOK A ROOM ---
Enter room number (101/102/201): 101
Enter guest name: Amit
Enter number of nights (1-30): 2
Booking created successfully.
Room 101 booked for Amit | 2 night(s)

------------------------------------------
                 HOTEL BILL
------------------------------------------
Guest name       : Amit
Room number      : 101
Room type        : Single
Number of nights : 2
Rate per night   : Rs. 2000
Room charge      : Rs. 4000
GST (12%)        : Rs. 480
------------------------------------------
TOTAL AMOUNT     : Rs. 4480
------------------------------------------
```

## 8. Example run: minimum stay

For Room 102, guest Neha, and 1 night:

```text
Room 102 booked for Neha | 1 night(s)
Room charge      : Rs. 3500
GST (12%)        : Rs. 420
TOTAL AMOUNT     : Rs. 3920
```

## 9. Example run: double-booking prevention

If Room 101 is already booked:

```text
Enter your choice (1-5): 2
Enter room number (101/102/201): 101
Room 101 is already booked by Amit.
Please choose another room.
```

## 10. Example run: cancellation

```text
Enter your choice (1-5): 4
Enter room number (101/102/201): 101
Booking for Amit in Room 101 has been cancelled.
Room 101 is now available.
```

## 11. How the file works

`bookings.txt` is a plain-text file. Each booking uses one line:

```text
101|Amit|2
102|Neha|1
```

The three values mean room number, guest name, and number of nights.
The program loads this file when it starts and saves it after each successful
booking or cancellation. Do not delete this file if you want to keep your bookings.

## 12. Test the project

### Manual tests from the assignment

| Test | Input / action | Expected result |
|---|---|---|
| Normal booking | Book 101 for Amit, 2 nights | Total Rs. 4,480 |
| Minimum booking | Book 102 for Neha, 1 night | Total Rs. 3,920 |
| Double booking | Try booking occupied Room 101 | Reject and ask for another room |
| Cancellation | Cancel Room 101 | Room 101 becomes available |


## 13. Python concepts used

- **Dictionary:** stores room details and each booking.
- **Lists:** The split("|") method creates a list of booking details, stored in the parts variable.
- **iteration:** uses for loops to go through room and booking records.
- **Functions:** separates tasks such as booking, cancellation, and billing.
- **If/elif/else:** selects the menu operation and checks conditions.
- **While loop:** keeps the menu running until the user exits.
- **File handling:** reads and writes `bookings.txt`.
- **Exception handling:** handles invalid numbers and file errors.

## 14. Important note

This is a single-user, console-based assignment project. It does not include
online payments, multiple simultaneous users, or a graphical interface because
those are not part of the supplied assignment requirements.
