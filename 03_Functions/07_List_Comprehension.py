# List comprehension = A concise way to create lists in python
#                      compact and easier to reas than traditional loops
#                     [expression for value in iterable if condition]

# with list 
doubles = []
for x in range(1, 11):
    doubles.append(x * 2)

print(doubles)

#
# formula = doubles = [expression for value in iterable if condition]
#                     [x * 2]     for x in range(1, 11)]

doubles = [x * 2 for x in range(1, 11)] # Double = mutiple by 2
triple = [y * 3 for y in range(1, 11)]  # Triple = mutiple by 3
squares = [z * x for z in range(1, 11)] # Squares = muultiple by itself
print(squares)

# with string 
drinks = ["matcha", "green tea", "coffee", "ice latte"]
drinks = [drink.upper() for drink in drinks]
drinks_char = [drink[0] for drink in drinks] # letter of drink with index "0"
print(drinks)
print(drinks_char)

# Now work with if condition
numbers = [1, -2, 3, -4, 5, -6, -7, 8]
positive_nums = [num for num in numbers if num >= 0]
negative_nums = [num for num in numbers if num > 0]
even_nums = [num for num in numbers if num % 2 == 0]
odd_nums = [num for num in numbers if num % 2 == 1]
print(even_nums)

# 
grades = [90, 84, 50, 41, 39, 70, 60]
passing_grade = [grade for grade in grades if grade >=50]

print(passing_grade)

