# used to store python data into json file 
import json

student={
    "name":"vaishnavi",
    "age": 23,
    "course":"MCA",
    "skills":["Python","ML","AI"]
}

with open ("Python-Fundamentals/17.JSON/student.json","w") as file:
    json.dump(student,file,indent=4)

print("JSON file created!..")