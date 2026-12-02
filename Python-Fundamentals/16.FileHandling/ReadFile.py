# Reading files
# There are different ways to read a file.
# Method	Use
# read()-	Reads all content or a specified number of characters
# readline()-	Reads one line
# readlines()-	Returns all lines as a list

# A. read()

with open("Python-Fundamentals/FileHandling/SimpleFile.txt","r") as file:
    print(file.read())

# B. readline()
# Reads a single line at a time.

with open("Python-Fundamentals/FileHandling/SimpleFile.txt","r")as file:
    print("Printing single line at a time: ",file.readline())

# C. readlines()
# Returns a list of lines.

with open("Python-Fundamentals/FileHandling/SimpleFile.txt","r") as file:
    print("Returns a list of lines", file.readlines())

# Why with is important:
# The file automatically closes when the with block ends, even if an error occurs inside it