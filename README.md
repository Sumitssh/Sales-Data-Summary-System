# Sales Data Summary System

## Description
A Python-based CLI project to manage product records using Pandas and CSV, designed to run directly via GitHub Actions.

## Features
- Add Product
- View Product (enter a Product ID to view one, or leave blank to view all)
- Delete Product (enter a Product ID to delete one, or leave blank to delete all)
- Total Products

## Technologies Used
- Python
- Pandas
- NumPy
- CSV
- GitHub Actions

## How to Run (GitHub Actions)

1. Click the **Actions** tab at the top of this repository.
2. Select **Sales Data Summary** in the left sidebar.
3. Click the **Run workflow** dropdown button.
4. Choose an action and fill in the fields:
   - **Add Product:** Enter the product name in the value field (and the date in the date field, e.g., `YYYY-MM-DD`, if applicable).
   - **View Product:** Enter a Product ID to view one product, or leave blank to view all.
   - **Delete Product:** Enter a Product ID to delete one product, or leave blank to delete all.
   - **Total Products:** Leave the value field blank.
5. Click the green **Run workflow** button.
6. Click the completed workflow run → **run** → expand **Run program** to see the output. Any changes are automatically saved to `sales.csv`.

## Data Storage
Product details are stored in `sales.csv`.
