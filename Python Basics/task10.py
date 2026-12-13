#   OOP Basics


# Q.1 Create a car class with attributes  like brand ,model, and speed ,and methods to accelerate/brake.
class Car:
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self, amount):
        self.speed += amount
        print(f"{self.brand} {self.model} accelerated to {self.speed} km/h")

    def brake(self, amount):
        self.speed -= amount
        print(f"{self.brand} {self.model} slowed to {self.speed} km/h")
    def display_info(self):
        print(f"Car Brand: {self.brand}, Model: {self.model}, Speed: {self.speed} km/h")
        
# Create instances of the Car class
car1 = Car("Toyota", "Camry",180)
car2 = Car("Honda", "Civic",100)    
car3 = Car("Ford", "Mustang",10)

car1.display_info()
car1.accelerate(50)
car1.brake(20)

car2.display_info()
car2.accelerate(60)
car2.brake(30)

car3.display_info()
car3.accelerate(80)
car3.brake(40)


# Q.2 Create a BankAccount class with deposit and withdraw methods.
class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def display_balance(self):
        print(f"Account Number: {self.account_number}, Balance: {self.balance}")

bank_account = BankAccount("123456789", 1000)
bank_account.display_balance()  
bank_account.deposit(500)
bank_account.withdraw(200)


# Q.3 create a student class with a method to calculate average marks.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_average(self):
        if len(self.marks) == 0:
            return 0
        average = sum(self.marks) / len(self.marks)
        return average

    def display_info(self):
        average_marks = self.calculate_average()
        print(f"Student Name: {self.name}, Average Marks: {average_marks}")

student1 = Student("Alice", [85, 90, 78, 92])
student2 = Student("Bob", [76, 84, 88, 82])

student1.display_info()
student2.display_info()


# Q.4 create rectangle class with methods to find area and perimeter.
class Rectangle:
    def __init__(self,length,width):
        self.l=length
        self.w=width
    def area(self):
        area_rectangle=self.l*self.w
        return area_rectangle
        print(f"Area of rectangle: {area_rectangle}")
    def perimeter(self):
        perimeter_rectangle=2*(self.l+self.w)
        return perimeter_rectangle
        print(f"Perimeter of rectangle: {perimeter_rectangle}")

rect1=Rectangle(5,10)
rect1.area()
rect1.perimeter()


# Q.5 Create an Employee class that displays salary details.
class Employee:
    def __init__(self,name,position,salary):
        self.n=name
        self.p=position
        self.s=salary  

    def displays_info(self):
        print(f"Name: {self.n}")
        print(f"Position: {self.p}")
        print(f"Salary: {self.s}")

emp1=Employee("Aman","Manager",50000)
emp1.displays_info()
emp2=Employee("Rohan","Programmer",60000)
emp2.displays_info()


# Q.6 Create a Book class to store title ,author,and price , display details.
class Book:
    def __init__(self,title,author,price):
        self.t=title
        self.a=author
        self.p=price

    def displays_info(self):
        print(f"The title of the book is {self.t}")
        print(f"The author of the book is {self.a}")
        print(f"The price of this Book is {self.p}")

b1=Book("Python","Aman",50)
b1.displays_info()


# Q.7 Create a circle class to find area and circumference.
class Cricle:
    def __init__(self,radius):
        self.r=radius

    def area(self):
        area_circle=3.14*self.r*self.r
        return area_circle
        print(f"area of circle is {area_circle}")

    def circumference(self):
        circumference_circle=2*3.14*self.r
        return circumference_circle
        print(f"circumference of circle is {circumference_circle}")

c1=Cricle(5)
c1.area()
c1.circumference()


# Q.8 Create a laptop class with a method to apply discount on price.
class laptop:
    def __init__(self,brand,price):
        self.b=brand
        self.p=price

    def discount(self,discount):
        self.d=discount
        self.price=self.p-self.d
        return self.price

    def display_info(self):
        print(f"Brand: {self.b}")
        print(f"Price: {self.p}")
        print(f"Discount: {self.d}")
        print(f"Price after discount: {self.price}")

l1=laptop("hp",100000)
l1.discount(5000)
l1.display_info()


# Q.9 Create a flight class with seat booking functionality.
class Flight:
    def __init__(self, flight_no, total_seats):
        self.flight_no = flight_no
        self.total_seats = total_seats
        self.booked = set()

    def book_seat(self, seat_no):
        if not 1 <= seat_no <= self.total_seats:
            print(f"Seat {seat_no} does not exist.")
        elif seat_no in self.booked:
            print(f"Seat {seat_no} is already booked.")
        else:
            self.booked.add(seat_no)
            print(f"Seat {seat_no} booked on flight {self.flight_no}.")

    def available_seats(self):
        return self.total_seats - len(self.booked)

f1 = Flight("AI-202", 5)
f1.book_seat(2)
f1.book_seat(2)
f1.book_seat(9)
f1.book_seat(4)
print("Available seats:", f1.available_seats())


# Q.10 create a shop class with a method to add and list products.
class Shop:
    def __init__(self, name):
        self.name = name
        self.products = []

    def add_product(self, product, price):
        self.products.append((product, price))
        print(f"Added: {product} - Rs. {price}")

    def list_products(self):
        print(f"\nProducts in {self.name}:")
        if not self.products:
            print("No products available.")
        for i, (product, price) in enumerate(self.products, 1):
            print(f"{i}. {product} - Rs. {price}")


s = Shop("Vinit Mart")
s.add_product("Pen", 10)
s.add_product("Notebook", 60)
s.add_product("Bag", 799)
s.list_products()


