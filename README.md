# Stock Take System

## Overview

The **Stock Take System** is a simple Python application for managing inventory using an SQLite database. It allows users to add, view, update, and remove items and categories, making it easy to keep track of stock levels and organize items by category.

## Features

- **Category Management:**  
  Add, edit, or remove categories to organize your inventory.

- **Item Management:**  
  Add new items, update item details (name, stock, category), and remove items from the database.

- **Stock Checking:**  
  View all items in a category or check the details of a specific item by its ID.

- **Persistent Storage:**  
  All data is stored in an SQLite database (`inventory.db`), which is created automatically.

- **Interactive Menu:**  
  The program runs in a loop, presenting a menu for easy navigation and repeated use.

## How It Works

- On startup, the program creates two tables if they do not exist:
  - `categories`: Stores category names and IDs.
  - `stock`: Stores item details and links each item to a category.

- The main menu offers the following options:
  1. **Check all registered items in the database:**  
     View items by category.
  2. **Check stock of an item's ID from the database:**  
     View details of a specific item.
  3. **Add a new item to the database:**  
     Enter item name, stock, and select a category.
  4. **Remove an item from the database:**  
     Select an item to delete.
  5. **Update stock of an item in the database:**  
     Change item name, stock, or category.
  6. **Add, remove, or edit a category:**  
     Manage categories.
  7. **Exit the program:**  
     Safely close the application.

## Requirements

- Python 3.x
- No external dependencies (uses built-in `sqlite3`)

## Usage

1. **Clone or download the repository.**
2. **Run `main.py` using Python:**
   ```bash
   python main.py
   ```
3. **Follow the on-screen menu to manage your inventory.**

## Notes

- The database file (`inventory.db`) will be created in the project directory.
- All changes are saved automatically.
- The console can be cleared by adding a `clear_console()` function if desired.

## License

This project is provided for