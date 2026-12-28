# Sales Data Summary System

## Description
A Python-based CLI project to manage product records using Pandas and CSV, with support for running locally, in GitHub Codespaces, or directly via GitHub Actions.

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

## Requirements
- Python 3.10 or later
- Pandas
- NumPy
- VS Code (optional, for local editing)

## Installation
```bash
python -m pip install pandas numpy
```

## How to Run

### Option 1: Run Locally (VS Code)
1. Clone the repository:
   ```bash
   git clone https://github.com/Sumitssh/Sales-Data-Summary-System.git
   ```
2. Navigate to the project folder:
   ```bash
   cd Sales-Data-Summary-System
   ```
3. Run the program:
   ```bash
   python sales_data_summary.py
   ```

### Option 2: Run in GitHub Codespaces (Browser)
1. Click the green **<> Code** button at the top of this repository.
2. Switch to the **Codespaces** tab and click **Create codespace on main**.
3. Wait for the browser VS Code environment and terminal to load.
4. Run the setup and start the program in the terminal:
   ```bash
   pip install pandas numpy
   python sales_data_summary.py
   ```
5. *(Optional)* To save changes made to `sales.csv` back to GitHub:
   ```bash
   git add sales.csv
   git commit -m "Update sales data"
   git push
   ```

### Option 3: Run in GitHub Actions (No Coding Required)
1. Click the **Actions** tab at the top of this repository.
2. Select **Sales Data Summary** in the left sidebar.
3. Click the **Run workflow** dropdown button.
4. Choose an action:
   - `add`: Enter the product name in the value field.
   - `view`: Enter a Product ID to view one product, or leave blank to view all.
   - `delete`: Enter a Product ID to delete one product, or leave blank to delete all.
   - `total`: Leave the value field blank.
5. Click the green **Run workflow** button.
6. Click the completed workflow run → **run** → expand **Run program** to see the output. Any changes are automatically saved to `sales.csv`.

## Syncing Between VS Code and GitHub
- **Get latest changes from GitHub Actions:** `git pull`
- **Save local changes to GitHub:**
  ```bash
  git add sales.csv
  git commit -m "Update sales data"
  git push
  ```

## Data Storage
Product details are stored in `sales.csv`.
