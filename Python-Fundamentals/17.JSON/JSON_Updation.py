import json

with open("Python-Fundamentals/17.JSON/data.json", "r") as file:
    data = json.load(file)

# Update Amit's marks
data[0]["marks"] = 45

# Save updated data
with open("Python-Fundamentals/17.JSON/data.json", "w") as file:
    json.dump(data, file, indent=4)

print("Student data updated successfully!")