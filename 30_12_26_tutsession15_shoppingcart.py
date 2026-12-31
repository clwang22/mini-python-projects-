# Establishing the lists and total variable to store the food items, their prices, and the total cost of the shopping cart.
food = []
prices = []
total = 0
import time
print("--------------Welcome to the shop! --------------")


time.sleep(1) # Adding a small delay to simulate a more interactive experience for the user.
while True: # Loop to continuously prompt the user for food items and their prices until they indicate they are done.
    item = input("Enter a food item (or type 'done' to finish): ").strip()

    if item.lower() == "done":
        break

    try: # Attempting to convert the input to a float to check if it's a number. If it is, we prompt the user to enter an item instead. 
        # Reverse logic is used here to ensure that the user does not enter a number as an item.
        float(item)
    except ValueError:
        pass  # Not a number, so continue to the price prompt
    else:
        print("Numbers are not allowed. Please enter an item.")
        continue

    item_price = input(f"Enter the price for {item}: $").strip()
    food.append(item)
    prices.append(float(item_price))

print("--------------Shopping Cart Summary--------------")
# Looping through the food and prices lists to display each item with its corresponding price, while also calculating the total cost of the shopping cart.
for x in range(len(food)):
    print(f"{food[x]}: ${prices[x]:.2f}")
    total += prices[x]

print(f"Your total: ${total:.2f}")
