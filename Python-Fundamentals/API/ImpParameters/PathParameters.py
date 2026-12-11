# path parameters are values included directly inside the URL path

# mainly used to get specific resource

import requests

id=5
url=f"https://jsonplaceholder.typicode.com/users/{id}"
response= requests.get(url)
print(response.json())
print(response.status_code)

# f makes it an f-string.