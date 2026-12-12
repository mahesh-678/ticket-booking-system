"""Interactive command-line railway ticket booking system."""

from decimal import Decimal, InvalidOperation
from routes import ROUTES, TRAIN_TYPES, TRAVEL_CLASSES, PROMO_CODES, get_distance
from fare import (calculate_passenger_fare, calculate_travel_time, calculate_booking_subtotal, apply_promo, money)


def read_int(prompt, minimum=None, maximum=None):
    """Read and validate an integer without crashing on invalid input."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
            if minimum is not None and value < minimum:
                print(f"Please enter a value of at least {minimum}.")
                continue
            if maximum is not None and value > maximum:
                print(f"Please enter a value no greater than {maximum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_weight(prompt):
    """Read a non-negative baggage weight."""
    while True:
        raw = input(prompt).strip()
        try:
            value = Decimal(raw)
            if not value.is_finite() or value < 0:
                print("Baggage weight must be a valid non-negative number.")
                continue
            return value
        except InvalidOperation:
            print("Invalid weight. Enter a number such as 18 or 22.5.")


def choose_from_menu(title, options):
    """Display a numbered menu and return the selected option dictionary."""
    print(f"\n{title}")
    for key, item in options.items():
        extra = ""
        if "speed" in item:
            extra = f" | {item['speed']} km/hr"
        elif "baggage_allowance" in item:
            extra = f" | Free baggage: {item['baggage_allowance']} kg"
        print(f"{key}. {item['name']}{extra}")

    choice = read_int("Enter your choice: ", 1, len(options))
    return options[str(choice)]


def choose_route():
    """Ask for source and destination until an available route is selected."""
    cities = sorted({city for route in ROUTES for city in route})
    print("\nAvailable cities:")
    for index, city in enumerate(cities, start=1):
        print(f"{index}. {city}")

    while True:
        source_choice = read_int("Select source city number: ", 1, len(cities))
        destination_choice = read_int("Select destination city number: ", 1, len(cities))
        source = cities[source_choice - 1]
        destination = cities[destination_choice - 1]

        if source == destination:
            print("Source and destination cannot be the same.")
            continue

        distance = get_distance(source, destination)
        if distance is None:
            print("That route is not available. Please choose another pair.")
            continue

        return source, destination, distance


def display_booking_summary(passengers, subtotal, discount, final_total, promo_message,
                            source, destination, distance, train, travel_class):
    print("\n" + "=" * 58)
    print("                 RAILWAY BOOKING SUMMARY")
    print("=" * 58)
    print(f"Route       : {source} to {destination}")
    print(f"Distance    : {distance} km")
    print(f"Train       : {train['name']}")
    print(f"Class       : {travel_class['name']}")
    hours, minutes = calculate_travel_time(distance, train["speed"])
    print(f"Travel time : approximately {hours} hr {minutes} min")
    print("-" * 58)

    for number, passenger in enumerate(passengers, start=1):
        print(f"\nPassenger {number}: {passenger['name']} (Age: {passenger['age']})")
        print(f"  Slab fare                  : INR {passenger['fare']['slab_fare']}")
        print(f"  After senior discount      : INR {passenger['fare']['after_senior_discount']}")
        print(f"  After train premium        : INR {passenger['fare']['after_train_premium']}")
        print(f"  After class premium        : INR {passenger['fare']['after_class_premium']}")
        print(f"  Baggage fee                : INR {passenger['fare']['baggage_fee']}")
        print(f"  Flat train surcharge       : INR {passenger['fare']['surcharge']}")
        print(f"  Passenger total            : INR {passenger['fare']['total']}")

    print("\n" + "-" * 58)
    print(f"Subtotal       : INR {money(subtotal)}")
    print(f"Promo discount : INR {money(discount)}")
    print(f"Promo status   : {promo_message}")
    print(f"FINAL TOTAL    : INR {money(final_total)}")
    print("=" * 58)
    print("Thank you for booking with us!")


def run_booking():
    print("\n" + "=" * 58)
    print("          WELCOME TO RAILWAY TICKET BOOKING")
    print("=" * 58)

    source, destination, distance = choose_route()
    train = choose_from_menu("Select train type:", TRAIN_TYPES)
    travel_class = choose_from_menu("Select travel class:", TRAVEL_CLASSES)

    passenger_count = read_int("\nEnter number of passengers: ", 1, 100)
    passengers = []
    passenger_fares = []

    for index in range(1, passenger_count + 1):
        print(f"\n--- Passenger {index} details ---")
        while True:
            name = input("Enter passenger name: ").strip()
            if name:
                break
            print("Name cannot be empty.")

        age = read_int("Enter age: ", 0, 120)
        baggage_weight = read_weight("Enter baggage weight in kg: ")

        fare = calculate_passenger_fare(
            distance=distance,
            age=age,
            train=train,
            travel_class=travel_class,
            baggage_weight=baggage_weight,
        )
        passengers.append({
            "name": name,
            "age": age,
            "baggage_weight": baggage_weight,
            "fare": fare,
        })
        passenger_fares.append(fare["total"])
        print(f"Fare for {name}: INR {fare['total']}")

    subtotal = calculate_booking_subtotal(passenger_fares)

    print("\nAvailable promo codes: ADG20 (20% off), WINTER500 (INR 500 off)")
    promo_code = input("Enter promo code (or press Enter to skip): ").strip()
    final_total, discount, promo_message = apply_promo(subtotal, promo_code, PROMO_CODES)

    display_booking_summary(
        passengers, subtotal, discount, final_total, promo_message,
        source, destination, distance, train, travel_class
    )


def main():
    while True:
        run_booking()
        again = input("\nWould you like to make another booking? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Exiting Railway Ticket Booking System.")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nBooking cancelled. Goodbye!")
