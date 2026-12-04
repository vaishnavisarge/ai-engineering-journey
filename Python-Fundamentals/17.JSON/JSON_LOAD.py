#load is used to read or load json data into python
# also used to read data stored in json file

import json
with open ("Python-Fundamentals/17.JSON/student.json","r") as file:
    data=json.load(file)
print(data)
print(type(data))

