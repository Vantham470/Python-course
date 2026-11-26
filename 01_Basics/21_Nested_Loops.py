# Nested loop = a loop within another loop(outer, inner)
#              outer loop:
#                inner loop:


for x in range(1, 10):

    print(x, end="") 
# use (end="") to make straight line 
# # you can put (dashes- or space in "- or ")

# To repeat that loop 

for x in range(3): # outer loop 
    for y in range(1, 10): # inner loop 
        print(y, end= " ")
    print() # use this if you don't want straight line


# Rows and Columns of rectangle 

rows = int(input("Enter the # of rows: "))
columns = int(input("Enter the # of columns: "))
symbol = input("Enter a symbol to use: ")

for x in range(rows):
    for y in range(columns):
        print(symbol, end="")
    print()
# Straight line we call "columns"
# Down line we call "Rows"

