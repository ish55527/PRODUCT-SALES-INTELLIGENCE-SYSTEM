import sqlite3
import os

def create_and_insert_db(df_products, df_customers, df_sales):
    os.makedirs("data", exist_ok=True)
   
    conn = sqlite3.connect("data/sales.db")
    cursor = conn.cursor()

# products table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL NOT NULL
    )
    """)

    #customers table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        city TEXT,
        signup_date DATE
    )
    """)

    # sales table with foreign Keys
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Sales (
        sale_id INTEGER PRIMARY KEY,
        product_id INTEGER NOT NULL,
        customer_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        sale_date DATE,
        FOREIGN KEY(product_id) REFERENCES Products(product_id),
        FOREIGN KEY(customer_id) REFERENCES Customers(customer_id)
    )
    """)

    df_products.to_sql("Products", conn, if_exists="replace", index=False)
    df_customers.to_sql("Customers", conn, if_exists="replace", index=False)
    df_sales.to_sql("Sales", conn, if_exists="replace", index=False)

    conn.commit()
    conn.close()
    print(" Database created, tables made, and cleaned data inserted.")
