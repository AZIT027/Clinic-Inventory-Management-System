import os

# --- GLOBAL CONFIGURATION ---
# Using a Set for menu validation for O(1) membership testing
VALID_CHOICES = {'1', '2', '3', '4'}

def menu():
    """Displays the CLI menu and ensures the user enters a valid choice."""
    print("""\n--- Clinic Inventory System ---
1. View Inventory
2. Update Stock
3. Add New Medicine
4. Save & Exit\n""") 
    
    choice = input('Choice : ')
    while choice not in VALID_CHOICES:
        print('Invalid entry. Please select 1, 2, 3, or 4.')
        choice = input('Choice : ')
    return choice

def load_data(filename):
    """
    PROBLEM SOLVED: Persistence. Loads pipe-delimited data into a nested dictionary.
    STRUCTURE: { 'ID': {'Name': str, 'Quantity': int, 'Category': str} }
    """
    inventory_dict = {}
    keys = ['Name', 'Quantity', 'Category'] 

    with open(filename, 'r') as f:
        for line in f:
            # Clean data and split by the pipe delimiter '|'
            data = line.strip().split('|')
            if not data or len(data) < 4: continue # Skip empty or malformed lines

            med_id = data[0]
            # Use zip to map headers to values; ensure Quantity is an integer
            details = dict(zip(keys, data[1:]))
            details['Quantity'] = int(details['Quantity']) 
            
            inventory_dict[med_id] = details
            
    return inventory_dict

def display_inventory(inventory_dict):
    """FUNCTIONALITY: Iterates through the nested structure to print a clean report."""
    print(f"{'ID':<10} | {'Name':<15} | {'Qty':<6} | {'Category'}")
    print("-" * 50)
    for med_id, data in inventory_dict.items():
        print(f"{med_id:<10} | {data['Name']:<15} | {data['Quantity']:<6} | {data['Category']}")

def update_stock(inventory_dict):
    """
    FUNCTIONALITY: Updates existing quantities.
    OPTIMIZATION: Uses O(1) dictionary lookup instead of looping through all items.
    """
    given_id = input('Enter ID to update: ')

    if given_id in inventory_dict:
        print(f"Current quantity: {inventory_dict[given_id]['Quantity']}")
        try:
            change = int(input('Amount to add (negative to subtract): '))
            # Perform arithmetic directly on the integer value
            inventory_dict[given_id]['Quantity'] += change
            print(f"Success! New quantity for {inventory_dict[given_id]['Name']}: {inventory_dict[given_id]['Quantity']}")
        except ValueError:
            print("Error: Please enter a valid whole number for the quantity.")
    else:
        print(f"Error: Medicine ID '{given_id}' not found.")
    
    return inventory_dict

def add_item(inventory_dict, id_set):
    """
    FUNCTIONALITY: Adds new medicine to the registry.
    VALIDATION: Uses a Set to ensure Medicine IDs remain unique (Primary Key logic).
    """
    new_id = input('Enter New ID: ').strip()
    
    # Set lookup is O(1) - mathematically the fastest way to check for duplicates
    if new_id in id_set:
        print(f"Error: ID {new_id} already exists. Operation cancelled.")
        return inventory_dict

    name = input('Enter Name: ')
    try:
        qty = int(input('Enter Quantity: '))
    except ValueError:
        print("Invalid quantity. Defaulting to 0.")
        qty = 0
        
    category = input('Enter Category: ')

    # Sync both the Set and the Dictionary
    id_set.add(new_id)
    inventory_dict[new_id] = {'Name': name, 'Quantity': qty, 'Category': category}
    print(f"Success: {name} added under ID {new_id}.")
    return inventory_dict

def save_data(filename, inventory_dict):
    """
    FUNCTIONALITY: Serializes dictionary data back to the text file.
    ENGINEERING NOTE: Opens file in 'w' mode once to overwrite stale data with current state.
    """
    try:
        with open(filename, 'w') as f:
            for med_id, data in inventory_dict.items():
                # Convert values to strings and join them with the pipe delimiter
                line = f"{med_id}|{data['Name']}|{data['Quantity']}|{data['Category']}\n"
                f.write(line)
        print(f"Data successfully synced to {filename}.")
    except Exception as e:
        print(f"Critical Error saving data: {e}")

# --- MAIN EXECUTION FLOW ---
# Ensuring the database file exists before starting
filename = input('Name of database (without .txt): ') + '.txt'
if not os.path.exists(filename):
    print(f"Creating new database file: {filename}")
    open(filename, 'a').close() 

inventory_dictionary = load_data(filename)

# POPULATING THE REGISTRY: Populate the set once at startup to optimize add_item lookups
Id_set = set(inventory_dictionary.keys())

while True:
    valid_choice = menu()

    if valid_choice == '1':
        display_inventory(inventory_dictionary)

    elif valid_choice == '2':
        inventory_dictionary = update_stock(inventory_dictionary)

    elif valid_choice == '3':
        inventory_dictionary = add_item(inventory_dictionary, Id_set)

    elif valid_choice == '4':
        save_data(filename, inventory_dictionary)
        print('Exiting program. Goodbye!')
        break