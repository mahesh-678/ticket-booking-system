# Railway Ticket Booking System

A modular, interactive command-line railway ticket booking system written in Python.

## Requirements

- Python 3.8 or later
- No external packages are required.

## Project structure

```text
Railway_Ticket_Booking/
├── main.py       # User interface and application flow
├── routes.py     # Route, train, class, and promo-code data
├── fare.py       # Fare calculations and promo application
└── README.md     # Instructions
```

## Run the program

1. Extract the ZIP file.
2. Open a terminal in the extracted `Railway_Ticket_Booking` folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use:

   ```bash
   python3 main.py
   ```

## Features

- Ten bidirectional routes.
- Three train types and three travel classes.
- Multiple passengers per booking.
- Individual passenger fare calculations.
- Senior citizen discount for passengers strictly older than 60.
- Free baggage allowance and excess baggage fee.
- Optional `ADG20` and `WINTER500` promo codes.
- Input validation and graceful handling of cancellation.

## Fare calculation order

For each passenger, the program follows the six steps in the assignment:

1. Slab fare: INR 100 base fare, plus INR 1/km for the first 100 km, INR 0.80/km for the next 200 km, and INR 0.60/km beyond 300 km.
2. Senior citizen discount: 40% off if age is strictly greater than 60.
3. Train premium: Fast Passenger 1.0x, Express 1.25x, Superfast 1.50x.
4. Class premium: Sleeper 1.0x, AC 3-Tier 1.5x, AC 2-Tier 2.0x.
5. Excess baggage: INR 15 per excess kilogram.
6. Flat surcharge: Superfast INR 100, Express INR 50, Fast Passenger INR 0.

After calculating each passenger's fare, fares are added to form the booking subtotal. One valid promo code may then be applied:
- `ADG20`: deducts 20% of the subtotal.
- `WINTER500`: deducts INR 500, without allowing the total to fall below zero.

## Implementation notes

- `main.py` coordinates input, menus, and output. It contains no fare formulas or route-distance data.
- `routes.py` contains static route and option data.
- `fare.py` contains fare, discount, booking subtotal, and travel-time calculations.
- Baggage charges are prorated for fractional excess kilograms (for example, 0.5 kg excess costs INR 7.50).
- Currency amounts are rounded to two decimal places.
