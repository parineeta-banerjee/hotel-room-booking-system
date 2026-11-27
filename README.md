# Hotel Room Booking System

A menu-driven Python console app to book hotel rooms, generate bills with GST, and cancel bookings. Booking records are saved in a text file.

## Features
- View room availability (Single, Double, Suite)
- Book a room (1 to 30 nights) with input validation
- Prevents double-booking of occupied rooms
- Generate a bill with 12% GST
- Cancel a booking
- Saves bookings in `bookings.txt`

## Rooms
| Room | Type   | Price per night |
|------|--------|----------------:|
| 101  | Single | Rs. 2,000       |
| 102  | Double | Rs. 3,500       |
| 201  | Suite  | Rs. 6,000       |

## Run
Requires Python 3.8+ (no external libraries).

```bash
python3 main.py
```

## Concepts used
Dictionaries, functions, loops, file handling, and exception handling.
