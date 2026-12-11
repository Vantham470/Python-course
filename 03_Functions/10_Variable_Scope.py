# variable scope = where a variable is visible and accessible in 
# scope resolution = (LEDGB) local -> Enclosed -> Global -> Built-in

#  variable scope                  
def func1():
    a = 1 
    print(a)

def func2():
    b = 2
    print(b)
# invoke the functions
func1()
func2()
# If we use the same variable name (x) in different functions, they will not interfere with each other because they are in different scopes. Each function has its own local scope, so the variable x in func3 is different from the variable x in func4.
def func3():
    x = 3
    print(x)

# 3 Local scope
def func5():
    x = 1
    print(x)
    def func6():  # Output is 1 and 8
        x = 8
        print(x)
    func6()

func5()
# 4 Enclosed scope
def func7():
    z = 100

    def func8(): # Output is 100 because in func8, don't have the value of Z, so it will look for the value of Z in the outer scope, which is func7, and it will find the value of Z as 100.
        print(z)
    func8()

func7()

# 5 Global scope meaning outside of all functions
def func9():
    # no local version of x
    print(x)

def func10():
    # no local version of x
    print(x)

# global variable
x = 200  # out put is 200 with both func9 and func10 because they will look for the value of x in the global scope, and they will find the value of x as 200.

func9()
func10()

# Built-in scope
from math import e

def func11():
    print(e) # Output is 2.718281828459045 because e is a built-in constant in the math module, and it is accessible in the built-in scope.

e = 3 # The output is 3 instead of "e math constant" because we have defined a global variable e with the value of 3, and it will override the built-in constant e in the math module when we call func11().

func11()

# if __name_ == "_main_": (this script can be imported OR run standalone)
# Function and classes im this module can be reused without the main block of code executing
# Good practice (code is modular,
#                help readability,
#                leave no global variables,
#                avoid unintended execution)

#                EX, library = import library for functionality
#                              when running library directly, display page


