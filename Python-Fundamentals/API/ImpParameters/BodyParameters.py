#Body parameters are values sent inside HTTP request body
# mainly used with POST, PUT, PATCH methods of http

import requests

url="https://jsonplaceholder.typicode.com/users"

users={
    "id": 99,
  "name": "Lenne Graham",
  "username": "Bet",
  "email": "Sinere@april.biz",
    
}

response= requests.post(url,json=users)
print(response.json())
print(response.status_code)