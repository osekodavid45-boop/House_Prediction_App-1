import pandas as pd
import random

# Locations
locations = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret"]

# Unit types with floor area ranges and bedrooms
unit_types = {
    "Studio": (20, 30, 0),
    "1BR": (30, 40, 1),
    "2BR": (45, 60, 2),
    "3BR": (60, 80, 3)
}

data = []

for i in range(1000):

    location = random.choice(locations)

    unit = random.choice(list(unit_types.keys()))

    min_area, max_area, bedrooms = unit_types[unit]

    floor_area = random.randint(min_area, max_area)

    floor_level = random.randint(1, 10)

    distance_to_cbd = random.randint(2, 25)

    # simple price estimation
    price = floor_area * random.randint(25000, 35000)

    data.append([
        location,
        unit,
        floor_area,
        bedrooms,
        floor_level,
        distance_to_cbd,
        price
    ])

df = pd.DataFrame(data, columns=[
    "location",
    "unit_type",
    "floor_area",
    "bedrooms",
    "floor_level",
    "distance_to_cbd",
    "price"
])

df.to_csv("kenya_affordable_housing.csv", index=False)

print("Dataset created successfully!")