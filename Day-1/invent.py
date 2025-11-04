inventory = {
    "laptop": 10,
    "mouse": 25,
    "keyboard": 15
}
# Adding a new item to inventory
inventory["monitor"] = 5

# Updating stock count for existing item
inventory["mouse"] += 10  
# Received 10 more mice
# Checking if 'keyboard' exists and is in stock
item = "keyboard"
if item in inventory and inventory[item] > 0:
    print(f"{item.capitalize()} is in stock: {inventory[item]} available.")
else:
    print(f"{item.capitalize()} is out of stock or not found.")
# Printing full inventory
print("\n=== Current Inventory ===")
for item, stock in inventory.items():
    print(f"{item.capitalize()}: {stock} in stock")

