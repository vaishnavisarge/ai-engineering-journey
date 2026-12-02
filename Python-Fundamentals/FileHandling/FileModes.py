# File handling allows Python to create, read, write, modify and store data in files permanently.

# Normally, variables store data temporarily in RAM. When the program stops, that data may be lost. 
# Files allow us to preserve information.

# Opening a file
# Python uses the open() function to access files.

file = open("Python-Fundamentals/FileHandling/SimpleFile.txt", "r")
print(file.read())
file.close()

# File modes
# Mode	Meaning	                 File exists?
# r-	Read	                 Must exist
# w-	Write	                 Creates or overwrites
# a-	Append	                 Creates or adds to existing
# x-	Exclusive creation	     Error if already exists
# r+-	Read and write	         Must exist
# w+-	Read and write	         Creates or overwrites
# a+- 	Read and append	         Creates or appends

