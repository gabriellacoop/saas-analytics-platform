import pandas as pd
import random
from faker import Faker

fake = Faker()

def generate_customers(n=100):
    data = {
        'name': [fake.name() for _ in range(n)],
        'email': [fake.email() for _ in range(n)],
        'subscription_date': [fake.date_this_decade() for _ in range(n)],
        'churn_date': [None if random.random() > 0.5 else fake.date_this_decade() for _ in range(n)]
    }
    return pd.DataFrame(data)