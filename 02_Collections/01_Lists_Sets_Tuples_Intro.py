# Collection = single "variable" used to store multiple value
#   List  = [] ordered and changeable. Duplicates OK
#   Set   = {} understood and immutable, but Add/remove OK. No Duplicates
#   Tuple = () ordered and unchangeable. Duplicate OK FASTER 



cars = ["BMW", "AUDI", "LAMBORGHINI", "BUGATTI","FERRARI"]

# Description methods
# print(dir(cars))
# print(help(cars))
# print(len(cars))
print("BMW" in cars) # It true because BMW have in cars[], not true if smt is not in []

# To change values we use 
cars[0] = "TOYOTA" # it will print TOYOTA instead of BMW.
car.append("MECERDEZ") # append mean append means “add something to the end of a list.”
car.remove("BMW")
car.insert("LAMBORGHINI")
car.sort() # alphabetical order 
car.clear() # delete all the element
car.add("MOTOR")
car.pop() # Random remover

print(car.index("BMW")) # To find index
print(car.count("LAMBORGHINI")) # To count sth in element 

# print(cars[0])
for cars in cars:
   print(cars)

