# src/main.py
from database import init_db

def main():
    print("Starting Grocery Store Project...")
    init_db()  # Initialize the database

    # Sample code to add a product
    import sqlite3
    conn = sqlite3.connect("grocery_store.db")
    cursor = conn.cursor()

    # Insert a sample product
    cursor.execute("INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)"     ("Sugar", 40.0, 10))
    conn.commit()

    # Fetch all products
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    print("Products in store:")
    for product in products:
        print(product)

    conn.close()

if __name__ == "__main__":
    main()
