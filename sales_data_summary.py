"""Project: Sales Data Summary System
Description: Manage products using Pandas and NumPy.
"""

import os
import pandas as pd

# Constants
FILE_NAME = "sales.csv"

COLUMNS = [
    "S.No", "Product_ID", "Product",
    "Quantity", "Price", "Total_Sales"
]

# Create or load CSV file
if os.path.exists(FILE_NAME):
    sales_data = pd.read_csv(FILE_NAME)
else:
    sales_data = pd.DataFrame(columns=COLUMNS)
    sales_data.to_csv(FILE_NAME, index=False)

# Add missing columns
for column in COLUMNS:
    if column not in sales_data.columns:
        sales_data[column] = 0

# Calculate total sales
sales_data["Quantity"] = pd.to_numeric(
    sales_data["Quantity"], errors="coerce"
).fillna(0)

sales_data["Price"] = pd.to_numeric(
    sales_data["Price"], errors="coerce"
).fillna(0)

sales_data["Total_Sales"] = (
    sales_data["Quantity"] * sales_data["Price"]
)

sales_data = sales_data[COLUMNS]
sales_data["S.No"] = range(1, len(sales_data) + 1)
sales_data.to_csv(FILE_NAME, index=False)

# Save data
def save_data():
    """Save data into CSV file."""
    sales_data.to_csv(FILE_NAME, index=False)

# 1. Add Product
def add_product():
    """Add a new product."""

    try:
        product = input("Enter Product Name: ").strip()

        if not product:
            print("Product name cannot be empty!")
            return

        if product.lower() in sales_data["Product"].astype(str).str.lower().values:
            print("Product already exists!")
            return

        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price: "))

        if quantity <= 0 or price <= 0:
            print("Quantity and price must be greater than zero!")
            return

        if sales_data.empty:
            product_id = 1
        else:
            product_id = int(sales_data["Product_ID"].max()) + 1

        total_sales = quantity * price

        new_product = {
            "S.No": len(sales_data) + 1,
            "Product_ID": product_id,
            "Product": product,
            "Quantity": quantity,
            "Price": price,
            "Total_Sales": total_sales
        }

        sales_data.loc[len(sales_data)] = new_product

        save_data()

        print("Product added successfully!")
        print("Product ID:", product_id)

    except ValueError:
        print("Please enter valid values.")

# 2. View Product
def view_product():
    """View one product or all products."""

    product_id = input(
        "Enter Product ID (Press Enter to view all): "
    ).strip()

    if product_id == "":
        if sales_data.empty:
            print("No products found!")
        else:
            print(sales_data.to_string(index=False))

    else:
        try:
            product_id = int(product_id)

            product = sales_data[
                sales_data["Product_ID"] == product_id
            ]

            if product.empty:
                print("Product not found!")
            else:
                print(product.to_string(index=False))

        except ValueError:
            print("Enter a valid Product ID!")

# 3. Delete Product
def delete_product():
    """Delete one product or all products."""

    global sales_data

    product_id = input(
        "Enter Product ID (Press Enter to delete all): "
    ).strip()

    if product_id == "":
        if sales_data.empty:
            print("No products found!")
            return

        confirm = input("Delete all products? (y/n): ").lower()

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

            product = sales_data[
                sales_data["Product_ID"] == product_id
            ]

            if product.empty:
                print("Product not found!")
                return

            print(product.to_string(index=False))

            confirm = input("Delete this product? (y/n): ").lower()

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
            print("Enter a valid Product ID!")

# 4. Total Products
def total_products():
    """Display total number of products."""

    print("Total Products:", len(sales_data))

# Main Function
def main():
    """Display menu and run the program."""

    while True:

        print("\n===== SALES DATA SUMMARY =====")
        print("1. Add Product")
        print("2. View Product")
        print("3. Delete Product")
        print("4. Total Products")
        print("5. Exit")

        try:
            choice = int(input("\nEnter your choice (1-5): "))

            if choice == 1:
                add_product()
            elif choice == 2:
                view_product()
            elif choice == 3:
                delete_product()
            elif choice == 4:
                total_products()
            elif choice == 5:
                print("Exiting the program...")
                break
            else:
                print("Invalid choice! Select 1-5.")

        except ValueError:
            print("Please enter a valid number.")

# Run program
if __name__ == "__main__":
    main()
