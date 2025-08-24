import sqlite3
import pandas as pd
import random
from faker import Faker

fake = Faker()

def insert_cleaned_data(db_path: str, cleaned_data: dict[str, pd.DataFrame]):
    # Inserts cleaned pandas DataFrames into the existing SQLite DB
    with sqlite3.connect(db_path) as conn:
        for table, df in cleaned_data.items():
            df.to_sql(table, conn, if_exists="append", index=False)

def compute_summaries(db_path: str) -> dict[str, pd.DataFrame]:
    with sqlite3.connect(db_path) as conn:
        products = pd.read_sql("SELECT * FROM Products", conn)
        customers = pd.read_sql("SELECT * FROM Customers", conn)
        sales = pd.read_sql("SELECT * FROM Sales", conn)

    merged = sales.merge(products, on="product_id").merge(customers, on="customer_id")
    merged["revenue"] = merged["quantity"] * merged["price"]

    revenue_per_product = (
        merged.groupby(["product_id", "product_name"])["revenue"].sum().reset_index()
    )

    top_customers = (
        merged.groupby(["customer_id", "name"])["revenue"].sum()
        .reset_index()
        .sort_values(by="revenue", ascending=False)
        .head(5)
    )

    monthly_trends = (
        merged.assign(month=pd.to_datetime(merged["sale_date"]).dt.to_period("M"))
        .groupby("month")["revenue"]
        .sum()
        .reset_index()
    )

    category_breakdown = (
        merged.groupby("category")["revenue"].sum().reset_index()
    )

    city_summary = (
        merged.groupby("city")["revenue"].sum().reset_index()
    )

    return {
        "Revenue per Product": revenue_per_product,
        "Top Customers": top_customers,
        "Monthly Trends": monthly_trends,
        "Category Breakdown": category_breakdown,
        "City Summary": city_summary
    }

if __name__ == "__main__":
   
    product_names = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer",
                     "Tablet", "Headphones", "Smartphone", "Webcam", "Speakers"]
    categories = ["Electronics", "Accessories", "Office Equipment"]
    products_data = []
    for i in range(1, 51):  
        products_data.append({
            "product_id": i,
            "product_name": random.choice(product_names) + f" {i}",
            "category": random.choice(categories),
            "price": round(random.uniform(20, 2000), 2)
        })
    products_df = pd.DataFrame(products_data)

    
    customers_data = []
    for i in range(101, 151):  
        customers_data.append({
            "customer_id": i,
            "name": fake.name(),
            "email": fake.email(),
            "city": fake.city(),
            "signup_date": fake.date_between(start_date="-2y", end_date="today")
        })
    customers_df = pd.DataFrame(customers_data)

    sales_data = []
    sale_id_counter = 5001
    for _ in range(50): 
        sales_data.append({
            "sale_id": sale_id_counter,
            "product_id": random.randint(1, 50),
            "customer_id": random.randint(101, 150),
            "quantity": random.randint(1, 10),
            "sale_date": fake.date_between(start_date="-1y", end_date="today")
        })
        sale_id_counter += 1
    sales_df = pd.DataFrame(sales_data)

    cleaned_data = {
        "Products": products_df,
        "Customers": customers_df,
        "Sales": sales_df
    }

    insert_cleaned_data("sales.db", cleaned_data)
    print("Cleaned data inserted into sales.db\n")

    summaries = compute_summaries("sales.db")
    for name, df in summaries.items():
        print(f"--- {name} ---")
        print(df, "\n")
