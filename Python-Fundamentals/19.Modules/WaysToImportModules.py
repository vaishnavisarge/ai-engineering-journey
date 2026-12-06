# A. import module
# Imports the complete module.
import math
print(math.sqrt(4))
print(math.pi)
print(math.factorial(4))
# We access members using the dot (.) operator.


# B. from module import function
# Imports only the required function or variable.
from math import sqrt,factorial
print(sqrt(16))
print(factorial(5))


# C. import module as alias
# We can give a shorter name to a module using as.
import math as m
print(m.sqrt(25))
print(m.pow(9,2))


# D. from module import *
# Imports all public names from a module.
from math import *
print(math.pow(3,3))
print(math.pi)