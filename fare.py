"""Fare calculation functions. No user interaction or static route data belongs here."""

from decimal import Decimal, ROUND_HALF_UP

BASE_FARE = Decimal("100")
FIRST_SLAB_RATE = Decimal("1.00")
SECOND_SLAB_RATE = Decimal("0.80")
THIRD_SLAB_RATE = Decimal("0.60")
SENIOR_AGE_LIMIT = 60
SENIOR_DISCOUNT = Decimal("0.40")
EXCESS_BAGGAGE_RATE = Decimal("15")


def money(value):
    """Round a monetary amount to two decimal places."""
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate_slab_fare(distance):
    """Step 1: Base fare plus distance-based slabs."""
    distance = Decimal(str(distance))
    first = min(distance, Decimal("100"))
    second = min(max(distance - Decimal("100"), Decimal("0")), Decimal("200"))
    third = max(distance - Decimal("300"), Decimal("0"))

    fare = (
        BASE_FARE
        + first * FIRST_SLAB_RATE
        + second * SECOND_SLAB_RATE
        + third * THIRD_SLAB_RATE
    )
    return money(fare)


def calculate_passenger_fare(distance, age, train, travel_class, baggage_weight):
    """
    Calculate one passenger's fare in the exact six-step order from the brief.
    Returns a dictionary containing the fare breakdown.
    """
    # Step 1 — Slab fare
    step1 = calculate_slab_fare(distance)

    # Step 2 — Senior citizen discount (strictly above 60)
    if age > SENIOR_AGE_LIMIT:
        step2 = step1 * (Decimal("1") - SENIOR_DISCOUNT)
    else:
        step2 = step1

    # Step 3 — Train premium
    step3 = step2 * Decimal(str(train["premium"]))

    # Step 4 — Class premium
    step4 = step3 * Decimal(str(travel_class["multiplier"]))

    # Step 5 — Excess baggage fee
    allowance = Decimal(str(travel_class["baggage_allowance"]))
    excess_weight = max(Decimal(str(baggage_weight)) - allowance, Decimal("0"))
    baggage_fee = excess_weight * EXCESS_BAGGAGE_RATE
    step5 = step4 + baggage_fee

    # Step 6 — Flat surcharge
    step6 = step5 + Decimal(str(train["surcharge"]))

    return {
        "slab_fare": money(step1),
        "after_senior_discount": money(step2),
        "after_train_premium": money(step3),
        "after_class_premium": money(step4),
        "baggage_fee": money(baggage_fee),
        "surcharge": money(train["surcharge"]),
        "total": money(step6),
        "baggage_allowance": allowance,
        "excess_baggage": excess_weight,
    }


def apply_promo(subtotal, promo_code, promo_codes):
    """Apply at most one valid promo code. Invalid codes give no discount."""
    subtotal = Decimal(str(subtotal))
    code = promo_code.strip().upper()

    if not code:
        return money(subtotal), Decimal("0"), "No promo code applied."

    promo = promo_codes.get(code)
    if promo is None:
        return money(subtotal), Decimal("0"), "Invalid promo code. No discount applied."

    if promo["type"] == "percentage":
        discount = subtotal * Decimal(str(promo["value"])) / Decimal("100")
        message = f"{code}: {promo['value']}% discount applied."
    else:
        discount = min(Decimal(str(promo["value"])), subtotal)
        message = f"{code}: flat INR {promo['value']} discount applied."

    final_total = max(subtotal - discount, Decimal("0"))
    return money(final_total), money(discount), message



def calculate_travel_time(distance, average_speed):
    """Return approximate travel time as (hours, minutes)."""
    from decimal import Decimal
    total_minutes = round((Decimal(str(distance)) / Decimal(str(average_speed))) * 60)
    hours, minutes = divmod(total_minutes, 60)
    return hours, minutes


def calculate_booking_subtotal(passenger_fares):
    """Add all passenger fares to produce the booking subtotal."""
    from decimal import Decimal
    return money(sum((Decimal(str(fare)) for fare in passenger_fares), Decimal("0")))
