#  Modules & Libraries

# Q.1 Create a custom math module and import it in another file.
import mymath

print("Addition :", mymath.add(10,5))
print("Subtraction :", mymath.subtract(15,5))
print("Multiplication :", mymath.multiply(5,5))
print("Division :", mymath.divide(10,2))


# Q.2 Create a module to perfrom string operation.
import string

t="Hello World"

print("Original :",t)
print("Uppercase :",t.upper())
print("Lowercase :",t.lower())
print("Lenght :",len(t))
print("Replace :",t.replace("World","Python"))


# Q.3 Use random module to generate 5 random integer.
import random

for i in range(5):
    print(random.randint(1,50))


# Q.4  Use DateTime module to display current date and time.
import datetime

now = datetime.datetime.now()

print("Current Date :", now.date())
print("Current Time :", now.time())


# Q.5 Use math module to find factorial of a number.
import math

n=5
result=math.factorial(n)
print("Factorial of",n,"is :", result)


# Q.6 Create a package shapes with module for circle and rectangle.
import math

def circle_area(r):
    return math.pi * r * r

def rectangle_area(l, b):
    return l * b

print("Circle Area:", circle_area(5))
print("Rectangle Area:", rectangle_area(10, 5))


# Q.7 Import Multipe Functions From one Module and use them .
from calculator import add, subtract, multiply, divide


print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 5))