#query parameters are additional values passed through URL
#mainly used for searching, filtering, pagination, sorting etc

#multiple query parameters

# query parameter starts with ?

#e.g https://example.com/products?category=mobile&limit=20

import requests

url="https://jsonplaceholder.typicode.com/users"

params={
    "id":10
}

response= requests.get(url, params=params)
print(response.json())
print(response.status_code)