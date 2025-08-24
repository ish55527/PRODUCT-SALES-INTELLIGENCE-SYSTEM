import pandas as pd
import random
from faker import Faker

fake = Faker()

def generate_products(n=50):
    categories = ['Electronics', 'Clothing', 'Books', 'Home', 'Sports']
    products = []
    for i in range(1, n + 1):
        products.append({
            'product_id': i,
            'product_name': fake.word().capitalize(),
            'category': random.choice(categories),
            'price': round(random.uniform(10, 500), 2)
        })
    return pd.DataFrame(products)


def generate_customers(n=100):
    customers = []
    for i in range(1, n + 1):
        customers.append({
            'customer_id': i,
            'name': fake.name(),
            'email': fake.email(),
            'city': fake.city(),
            'signup_date': fake.date_between(start_date='-2y', end_date='today')
        })
    return pd.DataFrame(customers)


def generate_sales(n=500, num_products=50, num_customers=100):
    sales = []
    for i in range(1, n + 1):
        sales.append({
            'sale_id': i,
            'product_id': random.randint(1, num_products),
            'customer_id': random.randint(1, num_customers),
            'quantity': random.randint(1, 5),
            'sale_date': fake.date_between(start_date='-1y', end_date='today')
        })
    return pd.DataFrame(sales)
