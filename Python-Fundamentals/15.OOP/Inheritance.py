# main advantage of inheritance is code reusuability i.e accessing parent class properies
# into child class

# Basic Program

class Person:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)

class Child(Person):
    pass

obj= Child("Vaishnavi")
obj.display()


# Smart Waste Management System Program using Inheritance

class WasteBin:
    def __init__(self,location,capacity):
        self.location=location
        self.capacity=capacity
    def show_info(self):
        print(f"Location: {self.location}")
        print(f"Capacity: {self.capacity}")

class SmartBin(WasteBin):
    def __init__(self,location,capacity,waste_level):
        super().__init__(location,capacity)
        self.waste_level=waste_level

    def check_bin(self):
         percentage= (self.waste_level/self.capacity)*100
         if percentage >= 90:
            status = "Full - Immediate collection required"
         elif percentage >= 70:
            status = "Almost Full - Schedule collection"
         elif percentage >= 40:
            status = "Moderately Filled"
         else:
            status = "Low Waste - No collection required"
            
         print(f"Waste Level: {self.waste_level} litres")
         print(f"Fill Percentage: {percentage:.1f}%")
         print(f"Bin Status: {status}")

bin1= SmartBin("Campus Gate", 100, 55)
bin1.show_info()
bin1.check_bin()


bin1 = SmartBin("Campus Gate", 100, 95)
bin2 = SmartBin("Library", 200, 150)
bin3 = SmartBin("Canteen", 150, 50)
bin4 = SmartBin("Parking Area", 100, 20)

for bin_obj in [bin1, bin2, bin3, bin4]:
    print("\n--- Smart Bin Report ---")
    bin_obj.show_info()
    bin_obj.check_bin()
            