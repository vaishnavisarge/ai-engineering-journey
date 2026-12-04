# First load the JSON file, then use append()
# to add a new dictionary, and finally save it using json.dump().

import json

path = "Python-Fundamentals/17.JSON/data.json"

# Read JSON file
with open(path, "r") as file:
    data = json.load(file)

# New student record
new_student = {
    "id": 4,
    "name": "Sneha",
    "marks": 88
}

# Add new student
data.append(new_student)

# Save updated data
with open(path, "w") as file:
    json.dump(data, file, indent=4)

print("New student added successfully!")