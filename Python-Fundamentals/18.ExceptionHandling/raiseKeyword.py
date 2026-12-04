# The raise keyword is used to manually generate an exception.

# In other words, instead of waiting for Python to generate an error, 
# we can intentionally raise one when a particular condition is not satisfied.

age= int(input("Enter yopur age: "))
if age <18:
    raise ValueError("Age must be 18 or above")
print("Access granted succesfully!")

