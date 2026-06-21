"""GPS stub for pothole location tracking."""

import random


def get_current_location():
    # Returns a dummy GPS coordinate for development/testing.
    return {
        "latitude": 37.4219999 + random.uniform(-0.001, 0.001),
        "longitude": -122.0840575 + random.uniform(-0.001, 0.001),
    }


if __name__ == "__main__":
    print(get_current_location())
