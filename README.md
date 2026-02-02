<<<<<<< HEAD
# Story-user-3
=======
# Inventory Management System.

## Description.
This Python script allows you to manage a product inventory with CRUD (Create, Read, Update, Delete) operations, statistics calculation, and data persistence using CSV files.
It includes robust validations for user input, data loading and saving, and inventory merging or overwriting.
It uses a list of dictionaries to store products in memory.

## Requirements.
- Python 3 installed on the system.

## Usage.
1. Run the `inventory_h3.py` script in a Python environment.
2. Select an option from the menu (0-8).
3. To add a product: Enter the name, price, and quantity with validations.
4. To display inventory: All products are listed.
5. To search for a product: Enter the name to search for.
6. To update a product: Enter the name and modify the fields.
7. To delete a product: Enter the name to be deleted.
8. To calculate statistics: Display inventory metrics.
9. To save CSV: Export the inventory to a CSV file.
10. TO load CSV: Import products from a CSV file.
11. Select 0 to exit.

## Main Functions.
- `add_product()`: Adds a new product with strict validations.
- `show_inventory()`: Shows all products in the inventory.
- `search_product()`: Searches for a product by name.
- `update_product()`: Modifies the data of an existing product.
- `delete()`: Deletes a product by name.
- `calculate_statistics()`: Calculates and displays inventory statistics.
- `save_csv()`: Saves the inventory to a CSV file.
- `load_csv()`: Loads products from a CSV file with validations.
- `main()`: Main function that handles the interactive menu.

## Example of Execution.

```
Inventory Menu
1. Add product
2. Show inventory
3. Search for product
4. Update product
5. Delete product
6. Calculate statistics
7. Save CSV
8. Load CSV
0. Exit

Select an option (0-8): 1 
Enter product name: laptop
Enter product price: 1500
Enter product quantity: 10
!Product added successfully¡

Select an option (0-8): 2
Current inventory
Name: laptop | Quantity: 10 | Price: 1500

Select an option (0-8): 0
Exiting inventory 
```

## Validations.
- Name cannot be empty, consist solely of numbers, or be duplicated.
- Price and quantity must be valid positive numbres.
- When loading CSV, validate format, data types, and non-negative values.
- If a products is no found, the user is notified.
- Menu options must be between 0 and 8.

## Notes.
- Data is stored in memory and can be persisted in CSV.
- Upon startup, automatically loads from `inventory.csv` if it exists.
- Statistics include totals, averages, and featured products.
- Code commented to explain each section.
- Error handling for invalid files and entries.
>>>>>>> 7baee7c (Feat: New Files and Repository)
