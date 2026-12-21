# Polymorphism = Greek word that mean to "have any forms or faces"  
#                Poly = Many 
#                Morphe = Form
#                TWO WAY TO ACHIEVE POLYMORPHISM
#             1. Inheritance = An object could be treat of  the same type as a parent class
#             2. "Duck typing" = Object must have necessary attribute / method

 # 1 . Inheritance
from abc import ABC, abstractmethod

class Shape:
   @abstractmethod

   def area(self):
       pass
   

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius 

    def area(self):
        return 3.14 * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base 
        self.height =  height

    def area(self):
        return self.base * self.height * 0.5
    
class Pizza(Circle):
    def __init__(self, topping, radius):
        super().__init__(radius)
        self.topping = topping
       

shapes = [Circle(4), Square(5), Triangle(6, 7), Pizza("pepperoni", 15)]

for shape in shapes:
    print(f"{shape.area()} cm^2")

# "Duck typing" = Another to way to achieve polymorphism besides the Inheritance
#                 Object must have the minimum necessary attributes / methods
#                "If it looks like a duck and quacks like a duck, it must be a duck."

class Animal:
    alive = True

class Dog(Animal):
    def speak(self):
        print("WOOF!")

class Cat(Animal):
    def speak(self):
        print("MEW!")

class Car:
    alive = False
    def speak(self):
        print("HONK!")

animals = [Dog(), Cat(), Car()]

for animal in animals:
    animal.speak()
    print(animal.alive)


