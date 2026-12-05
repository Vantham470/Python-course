# foucntion 

def greet(name):
    print("Damm bro!", name)

greet("Vanntham!")


def total_price():
    return 5 + 3 # if not use return so the ouput will be none value

def calculate_tax():
    return "10 USd"

# calling 
x = 10
x = calculate_tax()
x = total_price()

print(f"${x}")
print(calculate_tax)



# 
pi = 'global'
def bigger():
    pi = 'enclose'
    def smaller():
     nonlocal pi # n Python, nonlocal means:

#                 Use a variable from the nearest enclosing function (not global).

#                It allows a nested function to modify a variable that belongs to its outer function.
     print(pi)
     pi = 'local'

    smaller()
    print(pi)

bigger()
