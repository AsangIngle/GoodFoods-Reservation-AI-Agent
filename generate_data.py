import json
import random
import os  # Added this import

cuisines = ["Italian", "Mexican", "Chinese", "American", "Indian"]
locations = ["Nagpur", "Delhi", "Kanpur", "Bhopal", "Dhaka"]
times = [f"{h}:00" for h in range(11, 22)]  # 11 AM to 10 PM

restaurants = []
for i in range(1, 101):
    restaurant = {
        "id": i,
        "name": f"Restaurant {i}",
        "cuisine": random.choice(cuisines),
        "location": random.choice(locations),
        "capacity": random.randint(20, 100),
        "availability": {f"2023-10-{d:02d}": random.sample(times, random.randint(5, 10)) for d in range(1, 31)}
    }
    restaurants.append(restaurant)

# Create the data directory if it doesn't exist
os.makedirs("data", exist_ok=True)

with open("data/restaurants.json", "w") as f:
    json.dump(restaurants, f, indent=2)
