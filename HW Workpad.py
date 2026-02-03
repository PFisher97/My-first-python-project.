trip_name = "Summer Adventure 2026"
driver_name = "alex"
car_model = "Toyota RAV4"
start_point = "Vancouver"
destination_type = "COASTAL ROAD TRIP"
destinations = ["Seattle", "Portland", "San Francisco", "Los Angeles"]
distances = [175, 590, 435]
packing_items = ["Sunscreen", "Camera", "Tent", "Hiking Boots", "Snacks"]
total_distance = sum(distances)
mpg = 25
price_per_gal = 2.50
gas_cost = (total_distance / mpg)* price_per_gal
formatted_driver = driver_name.title()
formatted_trip_type = destination_type.lower()
first_stop = destinations[0]
last_stop = destinations[1]
print(f"Trip: {trip_name}")
print(f"Driver: {formatted_driver}")
print(f"First stop: {first_stop}")
print(f"Last stop: {last_stop}")
print(f"Total distance: {total_distance} miles")
print(f"Estimated gas cost: ${gas_cost:.2f}")
total_items = len(packing_items) + 8
print(f"Items to pack: {total_items}")


