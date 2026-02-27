import csv
import pandas as pd
import os

FILE = "cricket_shop.csv"

if not os.path.exists(FILE):
    with open(FILE, 'w', newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Product Name", "Category", "Price", "Quantity"])



def add_product():
    print("\n--- Add Product ---")

    name = input("Product Name: ")
    category = input("Category (Bat/Ball/Pads/Gloves/etc.): ")

    
    while True:
        price = input("Price (₹): ")
        try:
            float(price)
            break
        except ValueError:
            print("Please enter a valid number for price.")

    
    while True:
        quantity = input("Quantity in stock: ")
        if quantity.isdigit():
            break
        else:
            print("Please enter a valid whole number for quantity.")

    
    with open(FILE, 'a', newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, category, price, quantity])

    print("Product Added!")



def view_products():
    print("\n--- All Products ---")

    df = pd.read_csv(FILE)
    print(df.to_string(index=False))

    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

    total_value = (df["Price"] * df["Quantity"]).sum()
    print(f"\nTotal Stock Value: ₹{total_value}")



def search_product():
    print("\n--- Search Product ---")

    df = pd.read_csv(FILE)

    search_name = input("Enter product name to search: ").strip().lower()

    result = df[df["Product Name"].str.lower().str.contains(search_name)]

    if result.empty:
        print("No matching product found.")
    else:
        print("\n--- Search Results ---")
        print(result.to_string(index=False))



while True:
    print("\n--- Cricket Shop ---")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        search_product()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")