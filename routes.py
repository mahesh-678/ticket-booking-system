"""Static route, train, and travel-class data for the railway booking system."""

ROUTES = {
    ("New Delhi", "Mumbai"): 1460,
    ("New Delhi", "Kolkata"): 1525,
    ("New Delhi", "Chennai"): 2200,
    ("New Delhi", "Hyderabad"): 1670,
    ("Mumbai", "Kolkata"): 1970,
    ("Mumbai", "Chennai"): 1300,
    ("Mumbai", "Hyderabad"): 711,
    ("Kolkata", "Chennai"): 1200,
    ("Kolkata", "Hyderabad"): 1600,
    ("Chennai", "Hyderabad"): 633,
}

# The routes are bidirectional. This helper also accepts the reverse direction.
def get_distance(source, destination):
    """Return route distance in kilometres, or None if the route is unavailable."""
    return ROUTES.get((source, destination), ROUTES.get((destination, source)))


TRAIN_TYPES = {
    "1": {"name": "Superfast", "speed": 120, "premium": 1.50, "surcharge": 100},
    "2": {"name": "Express", "speed": 110, "premium": 1.25, "surcharge": 50},
    "3": {"name": "Fast Passenger", "speed": 90, "premium": 1.00, "surcharge": 0},
}

TRAVEL_CLASSES = {
    "1": {"name": "Sleeper", "multiplier": 1.0, "baggage_allowance": 20},
    "2": {"name": "AC 3-Tier", "multiplier": 1.5, "baggage_allowance": 30},
    "3": {"name": "AC 2-Tier", "multiplier": 2.0, "baggage_allowance": 40},
}

PROMO_CODES = {
    "ADG20": {"type": "percentage", "value": 20},
    "WINTER500": {"type": "flat", "value": 500},
}
