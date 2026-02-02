# Flowchart of the complete system (CRUD + persistence).
# Data structure and modularization.
inventory = [] # List to store products.

def add_product(): # Function to add products to inventory.
    while True: 
        name = input("Enter the product name: ").strip().lower()
        if name == "":
            print("The name cannot be empty. Please try again.")
            continue
        elif name.isdigit():
            print("The name cannot be a number. Please try again.")
            continue
        break

    while True: # Loop to validate price.
        try:
            price = float(input("Enter the price of the product: "))
            if price < 0:
                print("The price cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    while True: # Loop to validate quantity.
        try:
            quantity = int(input("Enter the quantity of the product: "))
            if quantity < 0:
                print("The quantity cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Enter a valid number.")

    product = {'name': name, 'price': price, 'quantity': quantity}
    inventory.append(product)
    print(f"Product '{name}' successfuly added.")

def show_inventory(): # Function to display inventory products.
    if not inventory:
        print("The inventory is empty")
        return
    
    print("\n Current Inventory")
    for product in inventory:
        print(f"Name: {product['name']} | Quantity: {product['quantity']} | Price: {product['price']:.2f}")
    
def search_product(): # Function to search for products in inventory.
    name = input("What product are you looking for?: ").strip().lower()

    for product in inventory:
        if product["name"].lower() == name:
            print(f"\n Name: {product['name']} | Quantity: {product['quantity']} | Price: {product['price']:.2f}")
            return
        
    print("!Product not found!")

def update_product(): # Function to update a product in the inventory.
    name = input("Product to update: ").strip().lower()
    for product in inventory:
        if product["name"] == name:
            print(f"Current: {product['name']} | Quantity: {product['quantity']} | Price: {product['price']:.2f}")
            
            new_name = input(f"New name (Enter = to keep unchanged): ").strip().lower()
            if new_name:
                product['name'] = new_name

            quantity_input = input(f"New quantity (Enter to keep unchanged): ").strip()
            if quantity_input:
                try:
                    product['quantity'] = int(quantity_input)
                except ValueError:
                    print(f"Invalid amount → not updated.")

            price_input = input(f"New price (Enter to keep unchanged): ").strip()
            if price_input:
                try:
                    product['price'] = float(price_input)
                except ValueError:
                    print(f"Invalid price → not updated.")
            print(" !Product successfully updated! ")
            return
        
    print(" !Product not found! ")

def delete_product(): # Function to delete products from inventory.
    name = input("Product to delete: ").strip().lower()

    for i, product in enumerate(inventory):
        if product["name"].lower() == name:
            print(f"Deleting → {product['name']} (Price: ${product['price']:.2f}, Quantity: {product['quantity']})")

            confirm = input("Confirm deletion? (yes/no): ").strip().lower()
            if confirm not in ['sí', 'si', 's', 'y', 'yes']:
                print("Deletion canceled.")
                return
            
            deleted = inventory.pop(i)
            print(f" !Product '{deleted['name']}' successfully removed! ")
            return
        
    print(" !Product not found! ")

# Inventory statistics.
def calculate_statistics(): # Function to calculate basic statistics.
    if not inventory:
        print("The inventory is empty. There are no statistics to display.")
        return {}

    different_units = len(inventory)
    total_units = sum(p['quantity'] for p in inventory)
    total_value = sum(p['price'] * p['quantity'] for p in inventory)
    average_price = sum(p['price'] for p in inventory) / different_units

    most_expensive = max(inventory, key=lambda p: p['price'])
    highest_stock = max(inventory, key=lambda p: p['quantity'])
                                                                
    print(f"\n Inventory Statistics:")
    print(f"Total number of different products: {different_units}")
    print(f"Total number of units in stock: {total_units}")
    print(f"Total inventory value: {total_value:,.2f}")
    print(f"Average price per product: {average_price:,.2f}")
    print(f"Most expensive product: {most_expensive['name']} — ${most_expensive['price']:.2f}")
    print(f"Product with highest stock: {highest_stock['name']} — {highest_stock['quantity']} units")

    print("Subtotal per product:")
    for product in inventory:
        subtotal = product['price'] * product['quantity']
        print(f" - {product['name']:<20} ${subtotal:,.2f}")
    
    return {
        "different_units": different_units,
        "total_units": total_units,
        "total_value": total_value,
        "average_unit_price": average_price,
        "most_expensive": {"name": most_expensive['name'], "price": most_expensive['price'], "quantity": most_expensive['quantity']},
        "highest_stock": {"name": highest_stock['name'], "quantity": highest_stock['quantity'], "price": highest_stock['price']},
        "subtotals": [{"name": p['name'], "subtotal": p['price'] * p['quantity']} for p in inventory]
    }