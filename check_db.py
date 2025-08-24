
import sqlite3
conn = sqlite3.connect("data/sales.db")
cursor = conn.cursor()

# Show all tables
tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
print("📋 Tables in Database:", tables)

# Show first 5 rows from Products
products = cursor.execute("SELECT * FROM Products LIMIT 5").fetchall()
print("\n🛍 Products Sample:", products)

# Show first 5 rows from Customers
customers = cursor.execute("SELECT * FROM Customers LIMIT 5").fetchall()
print("\n👥 Customers Sample:", customers)

# Show first 5 rows from Sales
sales = cursor.execute("SELECT * FROM Sales LIMIT 5").fetchall()
print("\n📦 Sales Sample:", sales)

conn.close()
