# concession stand program

menu = { "BMW": 70,
             "LAMBO": 100,
             "BUGGATI": 150,
             "FERRARI": 90,
             "AUDI": 60
             }

cart = []
total = 0

print("-----------MENU-----------")
for key, value in menu.items():
    print(f"{key:10}: $M{value:.2f}")
print("--------------------------")

while True:
    car = input("What cars would you like to buy (q to quit): ").upper()
    if car == "q":
        break
    elif menu.get(car) is not None:
        cart.append(car)

    print(cart)


print("------YOU HAVE BUY------")
for car in cart:
        total += menu.get(car)
        print(car, end=" ")
print()
print(f"The total is $M{total:.2f}")

