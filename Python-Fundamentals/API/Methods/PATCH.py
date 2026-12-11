#used to update partial data/ specific fields of existing resource

import requests

url="https://jsonplaceholder.typicode.com/users/1"

data={
     "username": "Priya"
     
}

response= requests.patch(url, json=data)
print(response.text)
print(response.status_code)