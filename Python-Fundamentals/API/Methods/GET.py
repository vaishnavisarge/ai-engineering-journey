#retrieve data from server

import requests

response= requests.get("https://jsonplaceholder.typicode.com/users/1")
print(response.text)