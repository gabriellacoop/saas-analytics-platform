def validate_customer_data(df):
    if df['email'].isnull().any():
        raise ValueError("Email column contains null values")
    return True