#send data to server, commonly to create new resource

import requests

url="https://jsonplaceholder.typicode.com/users"

data={
    "id": 101,
      "name": "Leae Graham",
  "username": "Brt",
  "email": "Sinre@april.biz",
}

response= requests.post(url,json=data)

print(response.json())
print(response.status_code)