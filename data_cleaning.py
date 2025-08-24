import pandas as pd

def clean_products(df_products):
    df_products = df_products.drop_duplicates()
    df_products['price'] = df_products['price'].fillna(df_products['price'].median())
    df_products['category'] = df_products['category'].fillna('Unknown')
    df_products['product_name'] = df_products['product_name'].str.title()
    df_products['category'] = df_products['category'].str.title()

    return df_products

def clean_customers(df_customers):
    df_customers = df_customers.drop_duplicates()
    df_customers['email'] = df_customers['email'].fillna('noemail@example.com')
    df_customers['city'] = df_customers['city'].fillna('Unknown')
    df_customers['signup_date'] = pd.to_datetime(df_customers['signup_date'], errors='coerce')
    df_customers['signup_date'] = df_customers['signup_date'].fillna(pd.Timestamp.today())
    df_customers['name'] = df_customers['name'].str.title()
    df_customers['city'] = df_customers['city'].str.title()

    return df_customers

def clean_sales(df_sales):
    df_sales = df_sales.drop_duplicates()
    df_sales['quantity'] = df_sales['quantity'].fillna(1)
    df_sales['sale_date'] = pd.to_datetime(df_sales['sale_date'], errors='coerce')
    df_sales['sale_date'] = df_sales['sale_date'].fillna(pd.Timestamp.today())

    return df_sales
