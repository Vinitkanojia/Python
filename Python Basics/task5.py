#   Conditional Statements

# Q.1 Check if a person is eligible to vote (age >= 18).
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else :
    print("You are not eligible to vote")

    
# Q.2 Grade calculator based o marks : 90+ = A ,80+ = B, else C.
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
else:
    print("Grade C")


# Q.3 Simulate a traffic light red = stop , green = go , yellow = wait.
color = str(input("Enter your traffic light color :"))
if color == "Red":
    print("Stop")
elif color == "Yellow" :
    print("Please Wait")
elif color == "Green" :
    print("Go")
else :
    print("Invalid Color")


# Q.4 ATM withdrawal check suficient balance or not.
bal=int(input("Enter balance :"))
amount=int(input("Enter Withdrawal amount : "))
if bal >= amount:
    print("Withdrawal successful")
    bal=bal-amount
    print("Remaining balance : ", bal)
else:
    print("Insufficient Balance")


# Q.5 Check if a number is positive , negative or zero.
num=int(input("Enter Number :"))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative") 
else:
    print("Zero")


# Q.6 Check if a number lies within a given range.
num = int(input("Enter number :"))
if num >= 10 and num <= 50 :
    print("Number is Within range")
else:
    print("Number is not within range.")


# Q.7 Username & password verification.
username=input("Enter your username :")
password=input("Enter your password :")
if username == "vinit_kanojia" and password == "Vi@123":
    print("Login Successful")
else:
    print("Invalid Username or Password")


# Q.8 Electricity bill calaulator based on units cosumed.
units = input("Enter number of units consumed :")
if units <= 100:
    bill=units*2
elif units <= 200:
    bill=units*3
else:
    bill=units*5
print("Total Electricity bill is :",bill)


# Q.9 Simple calculator (add,subtract,multiply,divide).
num1=input("Enter first number :")
num2=input("Enter second number :")
print("operation to  performed :")
print("Adition : +")
print("Subtraction : -")
print("Multiplication : *")
print("Division : /")
operation=input("Enter operation to be performed :")
if operation == "+":
    print("Addition of two numbers is :",num1+num2)
elif operation == "-":
    print("Subtraction of two numbers is :",num1-num2)
elif operation == "*":
    print("Multiplication of two numbers is :",num1*num2)
elif operation == "/":
    print("Division of two numbers is :",num1/num2)
else:
    print("Invalid operation")


# Q.10 Check type of triangle(equilateral,isosceles,scalene).
a=input("Enter first side : ")
b=input("Enter Second side : ")
c=input("Enter third side : ")
if a==b and b==c:
    print("Triangle is equilateral")
elif a==b or b==c or a==c:
    print("Triangle is isosceles")
else:
    print("Triangle is scalene")





    


