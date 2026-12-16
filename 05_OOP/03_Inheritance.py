# Inheritance = Allow a class to inherit attributes and methods from another class
#               Help with code reusability and extensibility
#               class Child(parent)

# Simple real-life idea

#      Person → name, age

#      Student → person + student_id

#      Teacher → person + salary

# parent class
class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating!")

    def sleep(self):
        print(f"{self.name} is sleeping!")

# children class
class Dog(Animal):
    def speak(self):
        print("WOOF!")

class Cat(Animal):
    def speak(self):
        print("MOW!")

class Mouse(Animal):
    def speak(self):
        print("SQUEEK!")

dog = Dog("Bennie")
cat = Cat("Bob")
mouse = Mouse("Eri")

# print(dog.name)
# print(dog.is_alive)
dog.speak()
dog.sleep()
