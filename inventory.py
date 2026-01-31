import csv

# Load inventory from CSV file
inventory = []

try:
    with open('inventory.csv', 'r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row['quantity'] = int(row['quantity'])
            row['price'] = float(row['price'])
            inventory.append(row)
except FileNotFoundError:
    pass  # If file doesn't exist, start with empty inventory

# Function to save inventory to CSV
def save_inventory():
    with open('inventory.csv', 'w', newline='') as file:
        fieldnames = ['name', 'quantity', 'price']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for item in inventory:
            writer.writerow(item)

# Function to display current inventory
def display_inventory():
    print("\nCurrent Inventory:")
    if not inventory:
        print("Inventory is empty.")
    else:
        for item in inventory:
            print(f"Product: {item['name']}, Quantity: {item['quantity']}, Price: ${item['price']:.2f}")

# Function to add a new product or update an existing one
def add_or_update_product():
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    for item in inventory:
        if item['name'].lower() == name.lower():
            item['quantity'] = quantity
            item['price'] = price
            print("Product updated.")
            return

    inventory.append({'name': name, 'quantity': quantity, 'price': price})
    print("Product added.")

# Main program loop
def main():
    while True:
        print("\nInventory Management System")
        print("1. Display Inventory")
        print("2. Add/Update Product")
        print("3. Save and Exit")
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            display_inventory()
        elif choice == '2':
            add_or_update_product()
        elif choice == '3':
            save_inventory()
            print("Inventory saved. Goodbye!")

            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
