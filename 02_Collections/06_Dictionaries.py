# Dictionary = a collection of {key:value} pairs
#              ordered and changeable. duplicates

capitals = {"USA": "Washington D.C.", 
                "CAMBODIA": "Phnom Penh ", 
                "UK": "New York N.Y. ", 
                "RUSSIA": "Moscow"}

# print(dir(capitals))
#print(help(capitals))

print(capitals.get("USA"))
if capitals.get("Japanese"):
    print("That capital is exist")
else:
    print("The capital is not exist")

print(capitals)

capitals.update({"USA": "Detroit"}) # use to update information
capitals.pop("UK") # Remove only uk
capitals.popitem() # Remove the last one 
capitals.clear()   # remove all 

# keys = capitals.keys() # key is an object 
# for key in capitals.keys():
#  print(keys)

# you can use for loop to iterate over every key that is return from the key methods of your dictionary

# values = capitals.values()
# if value in capitals.values():
#    print(values)

# "item" : is return a dictionary object which is resembles a 2D list of tuples
items = capitals.items
for key, value in capitals.items():
    print(f"{key}: {value}")

