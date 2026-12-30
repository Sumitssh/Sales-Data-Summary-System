"""Project: Sales Data Summary System
Description: Manage products using Pandas.
"""
from datetime import datetime
import math
import os
import sys
import pandas as pd

# Constants
FILE_NAME = "sales.csv"
COLUMNS = ["S.No", "Product_ID", "Product", "Price", "Quantity", "Date"]
INTERACTIVE = sys.stdin.isatty()

# Create or load CSV file
if os.path.exists(FILE_NAME):
    sales_data = pd.read_csv(FILE_NAME)
else:
    sales_data = pd.DataFrame(columns=COLUMNS)
    sales_data.to_csv(FILE_NAME, index=False)

# Add missing columns and keep only required columns
for column in COLUMNS:
    if column not in sales_data.columns:
        sales_data[column] = ""

sales_data = sales_data[COLUMNS]
sales_data["S.No"] = range(1, len(sales_data) + 1)
sales_data.to_csv(FILE_NAME, index=False)

def ask(prompt):
    """Read input; show the prompt only to a person."""
    return input(prompt if INTERACTIVE else "").strip()

def red_alert(message):
    """Show a message in red."""
    if os.getenv("GITHUB_ACTIONS"):
        print(f"::error::{message}")
    else:
        print(f"\033[31m{message}\033[0m")

# Save data
def save_data():
    """Save data into CSV file."""
    sales_data.to_csv(FILE_NAME, index=False)

# 1. Add Product
def add_product():
    """Add a new product."""
    # Read all answers first, so none is left over for the menu
    product = ask("Enter Product Name: ")
    price_text = ask("Enter Price of one product: ")
    quantity_text = ask("Enter Quantity: ")
    date_text = ask("Enter Date (YYYY-MM-DD, press Enter for today): ")

    if not product:
        red_alert("Product name cannot be empty!")
        return

    if product.lower() in sales_data["Product"].astype(str).str.lower().values:
        red_alert("Product already exists!")
        return

    try:
        price = float(price_text)
    except ValueError:
        price = 0
    if not math.isfinite(price) or price <= 0:
        red_alert("Price must be a number greater than 0!")
        return

    try:
        quantity = int(quantity_text)
    except ValueError:
        quantity = 0
    if quantity <= 0:
        red_alert("Quantity must be a whole number greater than 0!")
        return

    if not date_text:
        date_text = datetime.now().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
        except ValueError:
            red_alert("Date must be in YYYY-MM-DD format!")
            return

    if sales_data.empty:
        product_id = 1
    else:
        product_id = int(sales_data["Product_ID"].max()) + 1

    sales_data.loc[len(sales_data)] = {
        "S.No": len(sales_data) + 1,
        "Product_ID": product_id,
        "Product": product,
        "Price": price,
        "Quantity": quantity,
        "Date": date_text,
    }
    save_data()
    print("Product added successfully!")
    print("Product ID:", product_id)

# 2. View Product
def view_product():
    """View one product or all products."""
    product_id = ask("Enter Product ID (Press Enter to view all): ")
    if product_id == "":
        if sales_data.empty:
            print("No products found!")
        else:
            print(sales_data.to_string(index=False, na_rep="-"))
    else:
        try:
            product_id = int(product_id)
            product = sales_data[sales_data["Product_ID"] == product_id]
            if product.empty:
                red_alert("Product not found!")
            else:
                print(product.to_string(index=False, na_rep="-"))
        except ValueError:
            red_alert("Enter a valid Product ID!")

# 3. Delete Product
def delete_product():
    """Delete one product or all products."""
    global sales_data
    product_id = ask("Enter Product ID (Press Enter to delete all): ")
    if product_id == "":
        if sales_data.empty:
            print("No products found!")
            return
        confirm = ask("Delete all products? (y/n): ").lower()
        if confirm == "y":
            sales_data = sales_data.iloc[0:0].copy()
            save_data()
            print("All products deleted successfully!")
        elif confirm == "n":
            print("Delete cancelled!")
        else:
            print("Please enter y or n.")
    else:
        try:
            product_id = int(product_id)
            product = sales_data[sales_data["Product_ID"] == product_id]
            if product.empty:
                red_alert("Product not found!")
                return
            print(product.to_string(index=False, na_rep="-"))
            confirm = ask("Delete this product? (y/n): ").lower()
            if confirm == "y":
                sales_data = sales_data.drop(product.index)
                sales_data = sales_data.reset_index(drop=True)
                sales_data["S.No"] = range(1, len(sales_data) + 1)
                save_data()
                print("Product deleted successfully!")
            elif confirm == "n":
                print("Delete cancelled!")
            else:
                print("Please enter y or n.")
        except ValueError:
            red_alert("Enter a valid Product ID!")

# 4. Total Products
def total_products():
    """Display total number of products and total price."""
    print("Total Products:", len(sales_data))
    if sales_data.empty:
        print("Total Price: 0")
        return
    prices = pd.to_numeric(sales_data["Price"], errors="coerce").fillna(0)
    quantities = pd.to_numeric(sales_data["Quantity"], errors="coerce").fillna(0)
    total_price = (prices * quantities).sum()
    print(f"Total Price: {total_price:.2f}")

# Main Function
def main():
    """Display menu and run the program."""
    actions = {1: add_product, 2: view_product, 3: delete_product, 4: total_products}
    while True:
        if INTERACTIVE:
            print("\n===== SALES DATA SUMMARY =====")
            print("1. Add Product")
            print("2. View Product")
            print("3. Delete Product")
            print("4. Total Products")
            print("5. Exit")
        try:
            choice = int(ask("\nEnter your choice (1-5): "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if choice == 5:
            if INTERACTIVE:
                print("Exiting the program...")
            break
        if choice in actions:
            actions[choice]()
        else:
            print("Invalid choice! Select 1-5.")
        if not INTERACTIVE:
            break  

# Run program
if __name__ == "__main__":
    main()
