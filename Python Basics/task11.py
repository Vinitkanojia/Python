#   OOP  Advanced


# Q.1 Create a base class Animal and Subclass Dog and Cat.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks!")
    
class Cat(Animal):
    def speak(self):
        print(f"{self.name} Meow!")

c1= Cat("Tom")
c1.speak()
d1=Dog("Seru")
d1.speak()   


# Q.2 Create a class hierarchy for vehicle --> car --> ElectricCar.
class Vehicle:
    def __init__(self,brand,wheels):
        self.b=brand
        self.w=wheels
        
    def display(self):
        print(f"Brand: {self.b}, Wheels: {self.w}")

class Car(Vehicle):
    def __init__(self,brand,doors):
        super().__init__(brand,4)
        self.d=doors

    def display(self):
        print(f"{super().display()} Doors: {self.d}")

class ElectricCar(Car):
    def __init__(self,brand,doors,battery_kwh):
        super().__init__(brand,doors)
        self.bt=battery_kwh

    def display(self):
        print(f"{super().display()} Battery: {self.bt} kWh")


v1=Vehicle("Toyota",4)
v1.display()

c1=Car("Honda",4)
c1.display()

e1=ElectricCar("Tesla",4,100)
e1.display()


# Q.3 Implement method overriding in a base and derived class.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks!")
    
class Cat(Animal):
    def speak(self):
        print(f"{self.name} Meow!")
        
d1=Dog("Dog")
d1.speak()


# Q.4 Demonstrate multiple inheritance with two parent classes.
class Father:
    def skills(self):
        print("Father is a good driver")

class Mother:
    def talent(self):
        print("Mother is a good cook")

class Child(Mother,Father):
    pass
    print("Child is a good student")

c1=Child()
c1.skills()
c1.talent()

        
# Q.5 Create a Polymorphic function that works with two parent classes.
import math
class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement area method")

class Circle(Shape):
    def __init__(self,radius):
        self.r=radius

    def area(self):
        area_circle=3.14*self.r*self.r
        print("Area of circle is",area_circle)

class Triangle(Shape):
    def __init__(self,breadth,height):
        self.b=breadth
        self.h=height

    def area(self):
        area_triangle=0.5*self.b*self.h
        print("Area of triangle is :",area_triangle)
           
def print_area(Shape):
     print(f"{type(Shape).__name__} area = {Shape.area():.2f}")

t1=Triangle(20,10) 
t1.area()


# Q.6 Create a Bnak System with Savingaccount and Currentaccount classes.
class Bank:
    def __init__(self,account_no,owner,balance=0):
        self.a=account_no
        self.o=owner
        self.b=balance

    def deposit(self,amount):
        if amount <= 0:
            print("Invalid amount")

        self.b+=amount 

    def withdraw(self,amount):
        if amount > self.b:
            print("Insufficient balance")

        self.b-=amount

    def display(self):
        print(f"Account number: {self.a}")
        print(f"Owner: {self.o}")
        print(f"Balance: Rs.{self.b}")

class SavingAccount(Bank):        
        def __init__(self, account_no, owner, balance=0,interest_rate=0.04):
            super().__init__(account_no, owner, balance)
            self.i=interest_rate

        def add_interest(self):
            self.b+=self.b*self.i

class CurrentAccount(Bank):
    def __init__(self, account_no, owner, balance=0,overdraft_limit=5000):
        super().__init__(account_no, owner, balance)
        self.o=overdraft_limit

    def withdraw(self, amount):
        if amount > self.b+self.o:
            print("Overdraft limit exceeded")
        self.b-=amount

sa=SavingAccount("123456789", "Vinit", 1000)
sa.deposit(500)
sa.add_interest()


# Q.7 Create a class with private attributes and getter/setter methods.
class Person:
    def __init__(self,name,age,city):
        self.name=name
        self.age=age
        self.city=city

    def get_name(self):
        return self.name

    def set_name(self,name):
        self.name=name

    def get_age(self):
        return self.age

    def set_age(self,age):
        self.age=age

    def get_city(self):
        return self.city

    def set_city(self,city):
        self.city=city

p=Person("vinit",20,"valsad")
p.get_name()
p.get_age()
p.get_city()

p.set_name("vinit kanojia")


# Q.8 Create a Teacher and Student class to show inheritance.
class Schoolmember:
    def __init__(self,name,age):
        self.n=name
        self.a=age

    def display(self):
        print(f"I am {self.n} , {self.a} years old.")

class Teacher(Schoolmember):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.s=subject

    def display(self):
        print(f"{super().display()} I teach {self.subject}.")

def Student(Schoolmember):
    def __init__(self,name,age,sciencemarks,mathsmarks,gkmarks):
        super().__init__(name,age)
        self.smarks=sciencemarks
        self.mmarks=mathsmarks
        self.gmarks=gkmarks

    def display(self):
        print(f"{super().display()} I got {self.smarks} marks in science, {self.mmarks} marks in maths and {self.gmarks} marks in GK")

t1=Teacher("Mr. Smith",45,"Maths")
s1=Student("Riya",45,80,90,70)
t1.display()
s1.display()


# Q.9 Create a MusicPlayer class and subclass Spotify to override play method.
class MusicPlayer:
    def play(self,song):
        print(f"Playing '{song}' on a generic music player.")

class Spotify(MusicPlayer):
    def play(self,song):
        print(f"Streaming '{song}' on Spotify.")

m1=MusicPlayer("Song A") 
m1.play() 
s1=Spotify("Song A")
s1.play()


# Q.10 Demonstrate the use of super() in inheritance.
class Parent:
    def __init__(self, name):
        self.name = name
    def display_info(self):
        print(f"Parent: {self.name}")
    
class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age
    def display_info(self):
        super().display_info()
        print(f"Child: {self.name}, Age: {self.age}")
    
p1=Parent("Aman")
p1.display_info()
c1=Child("Manav",20)
c1.display_info()

