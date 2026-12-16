# 1. multiple inheritance = inherit more than one class 
#                        C(A, B)

# 2. multilevel inheritance = inherit from a parent which inherits from another parent
#                          C(B) <= B(A) <= A

class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")
class Prey(Animal):  
    def flee(self):
        print(f"{self.name} is fleeing")
#              Prey and predator is parent class 
class Predator(Animal):
    def hunt(self):
        print(f"{self.name} is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass
#              Hawk and fish is children class
class Fish(Prey, Predator):
    pass

rabbit = Rabbit("Tom")
hawk = Hawk("John")
fish = Fish("Nemo")

fish.hunt() # in hunt 
fish.flee() # in prey
rabbit.hunt() # error because rabbit is in prey 

