#used to replace existing data

import requests

url="https://jsonplaceholder.typicode.com/users/1"

data={
    "id": 1,
  "name": "Lea Graham",
  "username": "Bret",
  "email": "Sincere@april.biz",
}

response= requests.put(url, json=data)
print(response.json())
print(response.status_code)
