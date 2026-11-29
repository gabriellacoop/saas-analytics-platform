import pandas as pd

def clean_customer_data(df: pd.DataFrame) -> pd.DataFrame:
    # Remove duplicates
    df = df.drop_duplicates()
    # Fill missing values
    df['email'] = df['email'].fillna('unknown@example.com')
    return df