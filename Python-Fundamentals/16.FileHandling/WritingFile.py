# The "w" mode creates a file if it doesn't exist. If the file already exists,
# its old contents are erased.

habit = input("Enter today's habit: ")

# Writing into the file
with open("Python-Fundamentals/FileHandling/SimpleFile.txt", "w") as file:
    file.write(f"Today's habit: {habit}\n")

# Reading from the file
with open("Python-Fundamentals/FileHandling/SimpleFile.txt", "r") as file:
    f1 = file.read()

print(f1)
print("Habit saved successfully!")


# If you run this program again, the previous content will be replaced.
# Important write() points
# - write() writes a string.
# - It does not automatically add a newline.
# - You must use \n if you want a new line.
# - write() returns the number of characters written.