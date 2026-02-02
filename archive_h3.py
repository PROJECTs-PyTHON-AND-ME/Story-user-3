import csv  # Import csv module for file handling.
from services_h3 import inventory  # Import inventory from services_h3.

# Save CSV (Output persistence).
def save_csv(inventory, name_file="inventory.csv", include_header=True):
    if not inventory:
        print("¡El inventario está vacío. No se guardó ningún archivo!")
        return False

    fieldnames = ['name', 'price', 'quantity']  # Define field names for CSV.

    try:
        with open(name_file, mode='w', newline='', encoding='utf-8') as file:
            if include_header:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                for i, product in enumerate(inventory, start=1):
                    row = {k: product.get(k, '') for k in fieldnames}
                    writer.writerow(row)
                    print(f"{i}. {row.get('name', '<no name>')} saved in {name_file}")
            else:
                writer = csv.writer(file)
                for i, product in enumerate(inventory, start=1):
                    writer.writerow([
                        product.get('name', ''),
                        product.get('price', ''),
                        product.get('quantity', '')
                    ])
                    print(f"{i}. {product.get('name', '<no name>')} saved in {name_file}")

        print(f"¡Inventory saved in {name_file}!")
        return True

    except Exception as e:
        print(f"¡An error occurred while writing the file!: {e}")
        return False

import csv
from services_h3 import inventory

# Load CSV (Input persistence + validations).
def load_csv(name_file="inventory.csv"): # Function to load inventory from a CSV file.
    loaded_products = []  # List to store valid products.
    errors = 0  # Counter for errors.

    try:
        with open(name_file, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            expected = ['name', 'price', 'quantity']
            if reader.fieldnames is None or [h.strip().lower() for h in reader.fieldnames] != expected:
                print("¡The CSV file format is incorrect!")
                return loaded_products, errors

            for row in reader:
                name = row.get('name', '').strip().lower()
                price_str = row.get('price', '').strip()
                quantity_str = row.get('quantity', '').strip()

                if not name or not price_str or not quantity_str:
                    errors += 1
                    continue

                try:
                    price = float(price_str)
                    quantity = int(float(quantity_str))

                    if price < 0 or quantity < 0:
                        errors += 1
                        continue

                    loaded_products.append({
                        'name': name,
                        'price': price,
                        'quantity': quantity
                    })

                except ValueError:
                    errors += 1
                    continue

    except FileNotFoundError:
        print(f"¡The file {name_file} was not found!")
    except UnicodeDecodeError:
        print(f"¡The file {name_file} cannot be decoded!")
    except Exception as e:
        print(f"¡An error occurred while reading the file: {e}!")

    return loaded_products, errors

# Load and ask the user whether to overwrite or merge the CSV file.
loaded_products, errors = load_csv()

print(f"\n {len(loaded_products)} valid products loaded")
print(f"Rows skipped: {errors}")

if not loaded_products:
    print("¡No products to import!")
else:
    option = input("Overwrite the current inventory? (y/n): ").strip().lower()

    if option == 'y':
        print("\n Overwriting the inventory...")
        inventory.clear()
        inventory.extend(loaded_products)
        action = "Inventory replaced"
    else:
        print("\n Merging with current inventory...")
        existing = {p['name']: p for p in inventory}

        for p in loaded_products:
            if p['name'] in existing:
                existing[p['name']]['price'] = p['price']
                existing[p['name']]['quantity'] += p['quantity']
            else:
                inventory.append(p)
        action = "Inventory merged"
    print(f"Action performed: {action}")