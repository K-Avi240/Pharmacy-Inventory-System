import csv
import os

FILE_NAME = 'medicines.csv'
FIELDNAMES = ['ID', 'Name', 'Quantity', 'Price']

def load_data():
    """Reads data from the CSV file into a list of dictionaries."""
    medicines = []
    if not os.path.exists(FILE_NAME):
        return medicines
    
    with open(FILE_NAME, mode='r', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row['Quantity'] = int(row['Quantity'])
            row['Price'] = float(row['Price'])
            medicines.append(row)
    return medicines

def save_data(medicines):
    """Writes the list of dictionaries back to the CSV file."""
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(medicines)

def add_medicine(medicines):
    name = input("Enter Medicine Name: ").strip().title()
    
    for med in medicines:
        if med['Name'] == name:
            print(f"\nNotice: '{name}' already exists (ID: {med['ID']} | Current Qty: {med['Quantity']}).")
            add_qty = int(input("Enter new quantity to add to existing stock: "))
            if add_qty < 0:
                print("Error: Quantity cannot be negative.")
                return
    
            med['Quantity'] += add_qty
            save_data(medicines)
            print(f"Stock updated! New Quantity for {name}: {med['Quantity']}")
            return
        
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))
    
    if quantity < 0 or price < 0:
        print("Error: Quantity and Price cannot be negative.")
        return

    if len(medicines) == 0:
        new_id = "M1"
    else:
        last_id = medicines[-1]['ID']
        new_id_num = int(last_id[1:]) + 1
        new_id = f"M{new_id_num}"

    new_med = {
        'ID': new_id,
        'Name': name,
        'Quantity': quantity,
        'Price': price
    }
    
    medicines.append(new_med)
    save_data(medicines)
    print(f"Medicine added. ID: {new_id} | {name} | Qty: {quantity} | Price: {price:.2f}")

def view_stock(medicines):
    if not medicines:
        print("No medicines in stock.")
        return
    print("\n--- Current Stock ---")
    for med in medicines:
        print(f"ID: {med['ID']} | Name: {med['Name']} | Qty: {med['Quantity']} | Price: {med['Price']:.2f}")

def sell_medicine(medicines):
    med_id = input("Enter Medicine ID to sell (e.g., M1): ").strip().upper()
    
    for med in medicines:
        if med['ID'] == med_id:
            sell_qty = int(input(f"Enter quantity of {med['Name']} to sell: "))
            
            if sell_qty < 0:
                print("Error: Cannot sell a negative quantity.")
                return
            
            if sell_qty > med['Quantity']:
                print(f"Insufficient stock. Available: {med['Quantity']}")
                return
            
            med['Quantity'] -= sell_qty
            bill = sell_qty * med['Price']
            save_data(medicines)
            
            print(f"Sold {sell_qty} units. Bill: {bill:.2f}")
            
            if med['Quantity'] == 0:
                print("Stock left: 0 | Out of stock!")
            else:
                print(f"Stock left: {med['Quantity']}")
            return
            
    print("Error: Medicine ID not found.")

def delete_medicine(medicines):
    med_id = input("Enter Medicine ID to delete (e.g., M1): ").strip().upper()
    for i in range(len(medicines)):
        if medicines[i]['ID'] == med_id:
            del medicines[i]
            save_data(medicines)
            print(f"Medicine {med_id} deleted.")
            return
    print("Error: Medicine ID not found.")

def low_stock_report(medicines):
    print("\n--- Low Stock Report ---")
    found_low_stock = False
    for med in medicines:
        if med['Quantity'] < 10:
            print(f"{med['ID']} | {med['Name']} | Qty: {med['Quantity']} (Low stock)")
            found_low_stock = True
    
    if not found_low_stock:
        print("All medicines have sufficient stock.")

def inventory_value(medicines):
    total_value = 0.0
    for med in medicines:
        total_value += (med['Quantity'] * med['Price'])
    print(f"Total inventory value: {total_value:.2f}")

def main():
    medicines = load_data()
    
    while True:
        print("\n=== Pharmacy Inventory System ===")
        print("1. Add Medicine")
        print("2. View Stock")
        print("3. Sell Medicine")
        print("4. Delete Medicine")
        print("5. Low Stock Report")
        print("6. Inventory Value")
        print("7. Exit")
        
        choice = input("Select an option (1-7): ").strip()
        
        if choice == '1':
            add_medicine(medicines)
        elif choice == '2':
            view_stock(medicines)
        elif choice == '3':
            sell_medicine(medicines)
        elif choice == '4':
            delete_medicine(medicines)
        elif choice == '5':
            low_stock_report(medicines)
        elif choice == '6':
            inventory_value(medicines)
        elif choice == '7':
            print("Exiting application...")
            break
        else:
            print("Invalid input! Please select between 1 and 7.")

if __name__ == "__main__":
    main()
