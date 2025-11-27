import json
import random

# Load data
with open("data/restaurants.json", "r") as f:
    restaurants = json.load(f)

def get_restaurants(cuisine=None, location=None, capacity=None):
    results = restaurants
    if cuisine:
        results = [r for r in results if r["cuisine"].lower() == cuisine.lower()]
    if location:
        results = [r for r in results if r["location"].lower() == location.lower()]
    if capacity:
        results = [r for r in results if r["capacity"] >= capacity]
    return results[:5]  # Limit to 5 for brevity

def make_reservation(restaurant_id, date, time, party_size):
    for r in restaurants:
        if r["id"] == restaurant_id and party_size <= r["capacity"]:
            if date in r["availability"] and time in r["availability"][date]:
                r["availability"][date].remove(time)
                return f"Reservation confirmed for {r['name']} on {date} at {time}."
    return "No availability or invalid details."

def recommend_restaurants(preferences):
    # Simple recommendation based on preferences (e.g., "spicy" -> Mexican/Indian)
    prefs = preferences.lower()
    if "spicy" in prefs:
        recs = [r for r in restaurants if r["cuisine"] in ["Mexican", "Indian"]]
    else:
        recs = random.sample(restaurants, 3)
    return recs[:3]

# Tool registry
tools = {
    "get_restaurants": get_restaurants,
    "make_reservation": make_reservation,
    "recommend_restaurants": recommend_restaurants
}