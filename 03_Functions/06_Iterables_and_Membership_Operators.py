# Iterable = An object/collection that can return its elements one at a time
#             allowing it to be interate over in a loop 

# 1. Tuple ()
numbers = (1, 2, 3, 4)

for number in numbers: # or you can reversed(number)
    print(number)

# 2. Set {}
# for set we can't reversed
drinks = {"coffee", "juice", "coca","milk"}

for drink in drinks:
    print(drink)

# 3. String ""
# name = "Sika Nita"
# for character in name:
#    print(character, end=" ")

# 4. dictionaries the most complicated {} same set 
#    but each element is a key value pair
my_dictionary = {"A": 1, "B": 2, "C": 3}

for key, value in my_dictionary.items():
    print(key, value) # display both (key and value) print(f"{key} = {value}")
# for key in my_dictionary: # display (key)
# for value in my_dictionary.value(): # display (value)

# Membership operators = used to test whether a value or variable is found in sequence
#                       (string, list, tuple, set, or dictionary)
#                       1. in
#                       2. not in 

word = "APPLE"
letter = input("Guess a letter in the secret word: ")

if letter  in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not found")

# set 
students = {"Vanntham", "Levinho", "Nita"}

student = input("Enter a name of a student: ")

if student in students:
    print(f"{student} is a student")
else:
    print(f"{student} was not found")

# reverse version
# students = {"Vanntham", "Levinho", "Nita"}

# student = input("Enter a name of a student: ")

# if student not in students:
#    print(f"{student} was not found")
# else:
#    print(f"{student} is a student")

# Dictionaries of grade
grades = {"Vanntham": "A", 
          "Levinho": "A", 
          "Nita": "A+"}

student = input("Enter a name of a student: ")

if student in grades:
    print(f"{student}'s grade is ")
else:
    print(f"{student} was not found")

#
email = "vanthamtyrano@gmail.com"

if "@" in email and "." in email:
    print("Valid email")
else:
    print("Invalid email")

