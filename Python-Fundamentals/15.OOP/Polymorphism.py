# The same method name can behave differently for different objects.

# There are mainly two types of Polymorphims
# 1.Complie Time- where complier has already decided which method to run when Method Overloading
# 2.Run Time- Dymaic execution of code at Run Time Method Overriding 

class EmergencyVehicle:
    def calculate_priority(self):
        return 1


class PublicBus:
    def calculate_priority(self):
        return 2


class RegularCar:
    def calculate_priority(self):
        return 3


vehicles = [EmergencyVehicle(), PublicBus(), RegularCar()]

for vehicle in vehicles:
    print(f"Traffic priority: {vehicle.calculate_priority()}")

# How it works
# - All three classes have the same method name: calculate_priority().
# - Each class provides its own implementation.
# - The loop calls the same method on different objects.
# - Python decides which method to execute based on the object's class.
