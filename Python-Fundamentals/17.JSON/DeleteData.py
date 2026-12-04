# Method 1: Using pop() (delete by index)
# Suppose you want to delete the second student (Priya).

import json
path="Python-Fundamentals/17.JSON/data.json"

#read data using loads

with open(path,"r") as file:
    data= json.load(file)

#delete data by index using pop
deleted_data= data.pop(1)

print("Deleted student:", deleted_data)


#saved data using dump
with open(path,"w") as file:
    json.dump(data,file,indent=4)

print("Student deleted successfully!")

