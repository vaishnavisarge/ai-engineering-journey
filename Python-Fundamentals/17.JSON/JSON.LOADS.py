# json.loads() – Read from a JSON string
# Sometimes JSON data comes directly from an API instead of a file.

import json

json_string = '''
{
    "product": "Laptop",
    "price": 55000,
    "available": true
}
'''

data = json.loads(json_string)

print(data)
print(data["product"])
print(data["price"])