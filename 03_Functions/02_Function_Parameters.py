# Founction = A block of reusable code
#             place () after the fouction name to invoke it 

def happy_birthday(name, age):
    print(f"Happy birthday to you {name}!")
    print(f"Your are {age} year old!")
    print("Happy birthday to you!")
    print()

happy_birthday("Vanntham", 20)
happy_birthday("Sengly", 19)
happy_birthday("levinho", 20)

# Another example 

def display_invoice(username, amount, due_date):
    print(f"Hello {username}")
    print(f"Your bill of $ {amount:.2f} is due: {due_date}")

display_invoice("levinho", 1500.90, "01/19")

# return = statemnt used to end a function
#          and send a result back to the caller



def add(x, y):
    z = x + y
    return z

def subtract(x, y):
    z = x - y
    return z

def multiply(x, y):
    z = x * y
    return z

def divide(x, y):
    z = x / y
    return z

print(add(1, 2))
print(subtract(1, 2))
print(multiply(1, 2))
print(divide(10, 5))

#
def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

full_name = create_name("Thieng", "vanntham")
print(full_name)

#

def create_name(surname, nickname):
    surname = surname[0].upper() + surname[1:]
    nickname = nickname[0].upper() + nickname[1:]
    return surname + " and " + nickname

surname = "vanntham"
nickname = "levinho"

print(create_name(surname, nickname))


