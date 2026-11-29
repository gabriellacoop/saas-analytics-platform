import pytest
import pandas as pd
from src.data_cleaning.clean_data import clean_customer_data

def test_clean_customer_data():
    raw_data = pd.DataFrame({'email': [None, 'test@example.com']})
    cleaned_data = clean_customer_data(raw_data)
    assert cleaned_data['email'].iloc[0] == 'unknown@example.com'