# used to convert python data into json string

import json

#python dictionary
profile= {
    "name":"Neha",
    "age":24,
    "skills":["Python","AL","ML"]
}

#converting above python dictionary into json string with using dumps()

data=json.dumps(profile,indent=4)
print(data)