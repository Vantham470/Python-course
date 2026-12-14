# object = A "bundle" of related attributes (variables) and methods (functions)
#          Ex. phone, cup, book 
#          You need a "class" to create many objects
# Attributes = variables that belong to an object or a class
# class = (blueprint) used to design the structure and layout of an object 
# 3. Attributes vs Methods (data vs behavior)
# Type	What it is	Example
# Attribute : Stores data	self.brand
# Method	: Does something	def drive()

# folder 1
from car import Car

car1 = Car("BMW", 2025, "blue", False)
car2 = Car("Lamborghini", 2026, "black", True)

print(car2.model)
print(car2.year)
print(car2.color)
print(car2.for_sale)

# car2.drive()
# car2.stop()
car2.describe()

# folder 2
class Car:
    def __init__(self, model, year, color, for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"You drive the {self.model}")

    def stop(self):
        print(f"You stop the {self.model}")

    def describe(self):
        print(f"{self.year} {self.color} {self.model}")


