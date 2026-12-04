try:
    file=open("Python-Fundamentals/17.JSON/student.json","r")
    print(file.read())

except FileNotFoundError:
    print("File does not exist")

else:
    print("File open successfully")

finally:
    file.close()