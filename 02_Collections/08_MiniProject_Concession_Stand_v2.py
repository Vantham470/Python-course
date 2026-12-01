# Ai style 

menu = {
    "BMW": 70,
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
    car = input("What car would you like to buy (q to quit): ").upper()

    if car == "Q":
        break

    if car in menu:
        cart.append(car)  # correct append
        print(f"Added {car} to cart.")
    else:
        print("Car not found in menu — try again.")

print("\nYour Cart:", cart)

for car in cart:
    total += menu[car]

print(f"Total: $M{total:.2f}")

