from data_generator import generate_products, generate_customers, generate_sales
from data_cleaning import clean_products, clean_customers, clean_sales
from database import create_and_insert_db
from analytics import compute_summaries
from reporting import generate_excel_report

df_products = generate_products(n=50)
df_customers = generate_customers(n=50)
df_sales = generate_sales(n=200, num_products=50, num_customers=50)

print(" Raw Products:")
print(df_products.head())

print("\n Raw Customers:")
print(df_customers.head())

print("\n Raw Sales:")
print(df_sales.head())


df_products = clean_products(df_products)
df_customers = clean_customers(df_customers)
df_sales = clean_sales(df_sales)

print("\n Cleaned Products:")
print(df_products.head())


create_and_insert_db(df_products, df_customers, df_sales)


summaries = compute_summaries("data/sales.db")
for name, df in summaries.items():
    print(f"\n {name}:\n", df.head())


generate_excel_report("data/sales.db", "sales_report.xlsx")

print("\n Pipeline complete! Database saved to data/sales.db and report saved to sales_report.xlsx")
