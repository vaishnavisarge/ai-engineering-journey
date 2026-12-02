# Append mode adds data at the end of a file without removing existing content.

topic= input("Enter what you have learned today: ")
with open("Python-Fundamentals/FileHandling/SimpleFile.txt","a") as file:
    file.write(f"Todays Learning Activity: {topic}\n")

print("Learning activity added!")


# Difference between w and a
# w	                        a
# Overwrites old data  	    Preserves old data
# Starts from beginning	    Writes at the end
# Creates file if missing	Creates file if missing