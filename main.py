# Importing needed libs
import sqlite3

# Initialize database connection and makes if not made
con = sqlite3.connect("inventory.db") # Change to what you want either to change name or to use a external db
cur = con.cursor()

# Makes tables if not made
cur.execute('''
    CREATE TABLE IF NOT EXISTS categories (
        category_id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_name TEXT NOT NULL UNIQUE
    )
''')

cur.execute('''
    CREATE TABLE IF NOT EXISTS stock (
        item_id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT NOT NULL,
        item_stock INTEGER NOT NULL,
        category_id INTEGER NOT NULL,
        FOREIGN KEY (category_id) REFERENCES categories(category_id)
    )
''')



# Function to check all items in the database
def item_db_check():
    # Show all categories
    cur.execute("SELECT category_id, category_name FROM categories")
    categories = cur.fetchall()
    print("Available categories:")
    for cat in categories:
        print(f"{cat[0]}: {cat[1]}")
    cat_id = input("Enter the category ID to view its items: ")
    try:
        cat_id = int(cat_id)  # Convert input to integer
    except ValueError:
        print("Invalid category ID.")
        return
    # Check if category exists
    cur.execute("SELECT category_name FROM categories WHERE category_id = ?", (cat_id,))
    if not cur.fetchone():
        print("Category not found.")
        return
    # Show items in the chosen category
    cur.execute("SELECT item_id, item_name, item_stock FROM stock WHERE category_id = ?", (cat_id,))
    items = cur.fetchall()
    if items:
        print("Items in this category:")
        for item in items:
            print(f"ID: {item[0]}, Name: {item[1]}, Stock: {item[2]}")
    else:
        print("No items found in this category.")

# Function to add a new item to the database
def make_item():
    item_name = input("Enter item name: ")
    item_stock = int(input("Enter item stock: ")
    )
    # Show available categories
    cur.execute("SELECT category_id, category_name FROM categories")
    categories = cur.fetchall()
    print("Available categories:")
    for cat in categories:
        print(f"{cat[0]}: {cat[1]}")
    category_id = input("Enter the category ID for this item: ")
    # Add the item using category_id
    cur.execute("INSERT INTO stock (item_name, item_stock, category_id) VALUES (?, ?, ?)", (item_name, item_stock, category_id))
    con.commit()
    print(f"Item '{item_name}' added with stock {item_stock} in category ID '{category_id}'.")

# Function to check stock of a specific item by its ID
def item_stock_check():
    cur.execute("SELECT category_id, category_name FROM categories")
    categories = cur.fetchall()
    print("Available categories:")
    for cat in categories:
        print(f"{cat[0]}: {cat[1]}")
    cat_id = input("Enter the category ID to view its items: ")
    cur.execute("SELECT item_id, item_name FROM stock WHERE category_id = ?", (cat_id,))
    items = cur.fetchall()
    print("Items in this category:")
    for item in items:
        print(f"{item[0]}: {item[1]}")
    item_id = input("Enter the item ID to view details: ")
    cur.execute("SELECT item_id, item_name, item_stock, category_id FROM stock WHERE item_id = ?", (item_id,))
    item = cur.fetchone()
    if item:
        cur.execute("SELECT category_name FROM categories WHERE category_id = ?", (item[3],))
        cat_name = cur.fetchone()[0]
        print(f"ID: {item[0]}, Name: {item[1]}, Stock: {item[2]}, Category: {cat_name}")
    else:
        print("Item not found.")

# Function to manage categories
def manage_categories():
    print("\nCategory Management:")
    print("1. Add a category")
    print("2. Edit a category")
    print("3. Remove a category")
    action = input("Choose an action (1-3): ")

    if action == "1":
        name = input("Enter new category name: ")
        try:
            cur.execute("INSERT INTO categories (category_name) VALUES (?)", (name,))
            con.commit()
            print(f"Category '{name}' added.")
        except sqlite3.IntegrityError:
            print("Category already exists.")

    elif action == "2":
        cur.execute("SELECT category_id, category_name FROM categories")
        for cat in cur.fetchall():
            print(f"{cat[0]}: {cat[1]}")
        cat_id = input("Enter the ID of the category to edit: ")
        new_name = input("Enter the new name: ")
        cur.execute("UPDATE categories SET category_name = ? WHERE category_id = ?", (new_name, cat_id))
        con.commit()
        print("Category updated.")

    elif action == "3":
        cur.execute("SELECT category_id, category_name FROM categories")
        for cat in cur.fetchall():
            print(f"{cat[0]}: {cat[1]}")
        cat_id = input("Enter the ID of the category to remove: ")
        cur.execute("DELETE FROM categories WHERE category_id = ?", (cat_id,))
        con.commit()
        print("Category removed.")

    else:
        print("Invalid action.")

# Removes a item in the db
def remove_item():
    # Show available categories
    cur.execute("SELECT category_id, category_name FROM categories")
    categories = cur.fetchall()
    print("Available categories:")
    for cat in categories:
        print(f"{cat[0]}: {cat[1]}")
    cat_id = input("Enter the category ID to view its items: ")
    cur.execute("SELECT item_id, item_name FROM stock WHERE category_id = ?", (cat_id,))
    items = cur.fetchall()
    print("Items in this category:")
    for item in items:
        print(f"{item[0]}: {item[1]}")
    item_id = input("Enter the item ID to remove: ")
    cur.execute("DELETE FROM stock WHERE item_id = ?", (item_id,))
    con.commit()
    print(f"Item with ID {item_id} removed.")

# Edits a item in the database
def update_item():
    # Show available categories
    cur.execute("SELECT category_id, category_name FROM categories")
    categories = cur.fetchall()
    print("Available categories:")
    for cat in categories:
        print(f"{cat[0]}: {cat[1]}")
    cat_id = input("Enter the category ID to view its items: ")
    cur.execute("SELECT item_id, item_name, item_stock FROM stock WHERE category_id = ?", (cat_id,))
    items = cur.fetchall()
    print("Items in this category:")
    for item in items:
        print(f"{item[0]}: {item[1]} (Stock: {item[2]})")
    item_id = input("Enter the item ID to update: ")

    print("What do you want to update?")
    print("1. Name")
    print("2. Stock")
    print("3. Category")
    update_choice = input("Enter choice (1-3): ")

    if update_choice == "1":
        new_name = input("Enter new item name: ")
        cur.execute("UPDATE stock SET item_name = ? WHERE item_id = ?", (new_name, item_id))
        con.commit()
        print("Item name updated.")
    elif update_choice == "2":
        new_stock = input("Enter new stock value: ")
        cur.execute("UPDATE stock SET item_stock = ? WHERE item_id = ?", (new_stock, item_id))
        con.commit()
        print("Item stock updated.")
    elif update_choice == "3":
        cur.execute("SELECT category_id, category_name FROM categories")
        categories = cur.fetchall()
        print("Available categories:")
        for cat in categories:
            print(f"{cat[0]}: {cat[1]}")
        new_cat_id = input("Enter new category ID: ")
        cur.execute("UPDATE stock SET category_id = ? WHERE item_id = ?", (new_cat_id, item_id))
        con.commit()
        print("Item category updated.")
    else:
        print("Invalid choice.")

# Main loop
while True:
    choice = input(
        "What do you want to do?\n"
        "1. Check all registered item in db\n"
        "2. Check stock of a items id from the db\n"
        "3. Add a new item to the db\n"
        "4. Remove an item from the db\n"
        "5. Update stock of an item in the db\n"
        "6. Add, remove or edit a category\n"
        "7. Exit the programme\n"
        "Enter choice (1-7): "
    )

    if choice == "1": # Check all items in the db
        item_db_check()

    elif choice == "2": # Check stock of a item by its id
        item_stock_check()

    elif choice == "3": # Add a new item to the db
        make_item()

    elif choice == "4": # Remove an item from the db
        remove_item()

    elif choice == "5": # Update stock of an item in the db
        update_item()

    elif choice == "6": # Add, remove or edit a category
        manage_categories()

    elif choice == "7": # Exit the programme
        print("Exiting the programme...")
        break

    else:
        print("Invalid choice")