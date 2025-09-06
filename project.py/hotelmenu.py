# Menu
menu = {
    'Pizza': 40,
    'Pasta': 50,
    'Burger': 30,
    'Fries': 50,
    'Salad': 20,
}

# Greeting and menu display
print("Welcome to Aryan Hotel")
print("Menu:")
print("Pizza: Rs 40")
print("Pasta: Rs 50")
print("Burger: Rs 30")
print("Fries: Rs 50")
print("Salad: Rs 20")
print(r"""
        █████╗ ██████╗ ██╗   ██╗ █████╗ ███╗   ██╗
       ██╔══██╗██╔══██╗██║   ██║██╔══██╗████╗  ██║
       ███████║██████╔╝██║   ██║███████║██╔██╗ ██║
       ██╔══██║██╔═══╝ ██║   ██║██╔══██║██║╚██╗██║
       ██║  ██║██║     ╚██████╔╝██║  ██║██║ ╚████║
       ╚═╝  ╚═╝╚═╝      ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝
                🍕 Welcome to Aryan Hotel 🍔
""")


# Start order
order_total = 0

# First item
item_1 = input("\nEnter the name of first item you want to order: ")
if item_1 in menu:
    order_total = order_total + menu[item_1]   # add price
    print(f"Your item {item_1} has been added.")
else:
    print(f"Sorry, {item_1} is not available.")

# Ask for second item
another_order = input("Do you want to order another item? (Yes/No): ")

if another_order == "Yes":
    item_2 = input("Enter the name of second item: ")
    if item_2 in menu:
        order_total = order_total + menu[item_2]
        print(f"Your item {item_2} has been added.")
    else:
        print(f"Sorry, {item_2} is not available.")

# Final total
print(f"\nThe total amount to pay is Rs {order_total}")
