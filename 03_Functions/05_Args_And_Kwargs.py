# *args and **kwargs
# *args    = allow you to pass multiple non-key arguement OR *args is aguement
# **kwargs = allow  you to pass multiple keyword-arguement OR **kwargs is keyword arguement
#           * unpacking operator
#           1. positional 2. default 3. keyword 4. ARBITRARY

# *args
def add(*args): # or you can change it to (*num)
    total = 0
    for arg in args:
        total += arg
    return total
    
print(add(1, 2)) # output will plus number in ()

#

def display_name(*args):
    for arg in args:
        print(arg, end=" ")

display_name("Prime", "Vanntham", "Tyrann")
print()

# **kwargs
def print_address(**kwargs):
    for key, value in kwargs.items(): # display key value
    # for value in kwargs.values():
        print(f"{key}: {value}")

print_address(Street="168", # key in address
              Songkat="labanseak", 
              district="Ochum", 
              province="Ratanakiri", 
              City="Banlung")

# Exercise use *args + **kwargs
def shipping_label(*args, **kwargs): # we can't add **kwargs be fore args
    for arg in args:             # (**kwargs, args) error syntax
        print(arg, end=" ")
    print()

    if "apt" in kwargs: 
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    elif "pobox" in kwargs:
        print(f"{kwargs.get('street')}")
        print(f"{kwargs.get('apt')}")
    else:
        print(f"{kwargs.get('street')}")

    print(f"{kwargs.get('continent')} {kwargs.get('countries')} {kwargs.get('zip')}")
# If we didn't use if elif statement and the keyword don't have in
# value so the output will be none 
# example : shipping_label("Prime", "vanntham",
# street=0111)
# 
        
                                   
shipping_label("Mr", "Renn-Je", "Levinho", 
               street="165",
               apt="#90",
               continent="United kingdom",
               countries="England",
               zip="3700")

