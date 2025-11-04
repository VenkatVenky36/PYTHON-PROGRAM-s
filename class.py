'''class Car:
    def __init__(self, brand, color):
        self.brand = brand      # car brand (ex: Toyota)
        self.color = color      # car color (ex: Red)

    def drive(self):
        print(f"{self.color} {self.brand} car on the way.", self)'''

#To create a class
'''
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def drive(self):
        print(f"{self.color} {self.brand} car on the way.")

#To create a object

my_car = Car("Toyota", "Red")
my_car.drive()

#To create a inhertiance

class Vehicle:
    def start(self):
        print("car started.")

class Bike(Vehicle):
    def ride(self):
        print("bike started.")

b = Bike()
b.start()  # Vehicle class taken method
b.ride()
'''
#Encapsulation
'''
class Account:
    def __init__(self):
        self.__balance = 0  # private variable

    def deposit(self, amount):
        self.__balance += amount

    def show_balance(self):
        print(f"balance: ₹{self.__balance}")

acc = Account()
acc.deposit(0)
acc.show_balance()

#Polymorphism
'''
/
'''
class Dog:
    def sound(self):
        print("break!")

class Cat:
    def sound(self):
        print("move!")

def make_sound(animal):
    animal.sound()

make_sound(Dog())
make_sound(Cat())'''



# abstraction

'''
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started")

c = Car()
c.start_engine()  # Output: Car engine started'''

# To create a class


class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start(self):
        print(f"{self.color} {self.brand} car is starting...")



# To create object

my_car = Car("Toyota", "Red")
my_car.start()

# To create self parameter

class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start(self):
        print(f"{self.color} {self.brand} car is starting...")



# To create object

my_car = Car("Toyota", "Red")
my_car.start()


#To create modify object properties

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# To Object create
s1 = Student("Venkat", 22)

# To Property access
print("Original Name:", s1.name)

# To Property modify
s1.name = "venky"
print("Modified Name:", s1.name) 

# to create create method

class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    @classmethod
    def from_string(cls, data):
        name, roll = data.split("-")
        return cls(name, int(roll))

s = Student.from_string("Venkat-101")
print(s.name)  # Output: Venkat
print(s.roll)  # Output: 101