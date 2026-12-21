# Decorator = A function that extends the behavior of another function
#             w/o modifying the base function 
#             Pass thr base function as an argument to be decorate

def add_sprinkles(func): # Decorator
    def wrapper(*args, **kwargs):
        print("*You add sprinkles 🎊 *")
        func(*args, **kwargs)
    return wrapper

def add_fudge(func): # Decorator
    def wrapper(*args, **kwargs):
        print("*You add fudge 🍫 *")
        func(*args, **kwargs)
    return wrapper

# Base function
@add_fudge
@add_sprinkles
def get_ice_cream(flavor):
    print(f"Here is your {flavor}ice cream 🍦")

get_ice_cream("chocolate")

