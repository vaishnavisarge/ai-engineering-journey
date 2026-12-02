# The x mode is used when you want to create a new file only.
with open("secret.txt", "x") as file:
    file.write("This file was created.")