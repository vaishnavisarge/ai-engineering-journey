# Protecting data inside a class and controlling how it can be accessed or modified.

# You can make private properties by using a double underscore __prefix
# To access private property we can craete getter method

# Program :digital locker where the PIN and stored valuables should not be 
# directly modified from outside the class.

class DigitalLocker:
    def __init__(self,pin,items):
        self.__pin=pin
        self.__items=items

    def unlock(self,enterned_pin):
        if enterned_pin==self.__pin:
            print("Locker unlocked!")
            print(f"Stored itmes: {self.__items}")
        else:
            print("Incorrect pin")

    def changePin(self,old_pin,new_pin):
        if old_pin == self.__pin:
            self.__pin=new_pin
            print("Pin change successfully")

        else:
            print("Invalid old pin")

obj= DigitalLocker(468,["Laptop","Phone"])
obj.unlock(123)

obj.unlock(468)
obj.changePin(468,123)

# How it works
# - __pin and __items are private-style attributes.
# - Double underscore __ triggers name mangling, making direct access harder.
# - unlock() controls access to the stored items.
# - change_pin() allows the PIN to be changed only after validation.
# - We don't expose the PIN directly through normal attribute access.