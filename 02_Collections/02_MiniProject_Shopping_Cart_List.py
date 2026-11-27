# Shopping card program

foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy ( q to quite): ")
    if food.lower() == "q":
        break

    else:
        price = float(input(f"Enter the price of a {food}: $"))
        foods.append(food)
        prices.append(price)


print("-----YOUR CARD ------")
for food in foods:
    print(food, end= " ")

for price in prices:
    total += price

print() # New line 
print(f"Your total is : $ {total}")

