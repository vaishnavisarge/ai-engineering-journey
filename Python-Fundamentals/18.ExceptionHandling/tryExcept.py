# Example: Online Shopping Payment

try:
    price=int(input("Enter product price: "))
    quantity=int(input("Enter product quantity: "))
    total= price/quantity
    print(total)
except ValueError:
    print("Enter valid value")

except TypeError:
    print("Enter valid data type")

except ZeroDivisionError:
    print("qunatity cannot be zero")
