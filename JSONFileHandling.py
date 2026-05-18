import json

# Create dictionary of cities and populations
cities = {
    "Delhi": 32000000,
    "Mumbai": 21000000,
    "Kolkata": 15000000
}

# Save data to cities.json
with open("cities.json", "w") as file:
    json.dump(cities, file)

# Load JSON data
with open("cities.json", "r") as file:
    data = json.load(file)

# Print each city and population
print("Cities and Populations:\n")

for city, population in data.items():
    print(city, ":", population)

# Ask user for new city
new_city = input("\nEnter new city name: ")
new_population = int(input("Enter population: "))

# Update dictionary
data[new_city] = new_population

# Save updated data
with open("cities.json", "w") as file:
    json.dump(data, file)

print("\nJSON file updated successfully!")