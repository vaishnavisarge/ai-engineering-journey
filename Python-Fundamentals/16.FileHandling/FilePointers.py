# When reading or writing, Python maintains a position inside the file called the file pointer.

# tell()-
# Returns the current position of the pointer.

# seek()-
# Moves the pointer to a specified position.

with open("Python-Fundamentals/FileHandling/SimpleFile.txt", "r") as file:
    print(file.tell())   # 0

    print(file.read(4))
    print(file.tell())   # 4

    file.seek(0)
    print(file.read(4))


# - seek(0) moves the pointer to the beginning.
# - tell() shows where the pointer currently is.
# These are useful when reading or manipulating file contents at specific positions.