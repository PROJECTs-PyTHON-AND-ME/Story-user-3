# Import functions from services_h3.
from services_h3 import (inventory, add_product, show_inventory, search_product, update_product, delete_product, calculate_statistics)
# Import functions from archive_h3.
from archive_h3 import (save_csv, load_csv)

def main(): # Function for the inventory menu.
    while True: 
        print("\n Inventory Menu")
        print("1. Add Product")
        print("2. Show Inventory")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Calculate Statistics")
        print("7. Save to CSV")
        print("8. Load from CSV")
        print("0. Exit")
        option = input("Select an option (0-8): ").strip()

        if option == '1':
            add_product()
        elif option == '2':
            show_inventory()
        elif option == '3':
            search_product()
        elif option == '4':
            update_product()
        elif option == '5':
            delete_product()
        elif option == '6':
            calculate_statistics()
        elif option == '7':
            name_file = input("Enter the name of the CSV file to save (Enter = inventory.csv): ").strip() or "inventory.csv"
            try:
                save_csv(name_file, inventory)
                print(f"Successfully saved to {name_file}")
            except Exception as e:
                print(f"Error saving to file: {e}")
        elif option == '8':
            name_file = input("Enter the name of the CSV file to load (Enter = inventory.csv): ").strip() or "inventory.csv"
            try:
                loaded_products, errors = load_csv(name_file)
                print(f"\n Loaded {len(loaded_products)} valid products")
                print(f"Rows skipped: {errors}\n")
                if not loaded_products:
                    print("!No products to imoprt¡")
                else:
                    response = input("Overwrite the current inventory? (y/n): ").strip().lower()
                    if response == 'y':
                        inventory.clear()
                        inventory.extend(loaded_products)
                        print("Inventory replaced")
                    else: 
                        existing= {p['name']: p for p in inventory}
                        for p in loaded_products:
                            if p['name'] in existing:
                                old = existing[p['name']]
                                if old['price'] != p['price']:
                                    print(f"Warninig: Price mismatch for '{p['name']}' → old=${old['price']}, new=${p['price']}")
                                old['quantity'] += p['quantity']
                            else:
                                inventory.append(p)
                    print(f"Inventory merged (qunatities added when name exists)")
            except Exception as e:
                print(f"Error loading from file: {e}")
        elif option == '0':
            print("Exiting inventory")
            break
        else:
            print("Invalid option. Please select a valid option (0-8).")

if __name__ == "__main__": 
    main()  # Call to main function to start the program.