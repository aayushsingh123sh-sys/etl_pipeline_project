import pandas as pd
from sqlalchemy import create_engine

def extract_data(file_path):
    print(f"Extracting data from {file_path}...")
    return pd.read_csv(file_path)

def transform_data(df):
    print("Transforming data...")

    # 1. Drop rows where 'purchase_amount' is missing
    df.dropna(subset=['purchase_amount'], inplace=True)

    # 2. Fix the names: Make them Title Case
    df['full_name'] = df['full_name'].str.title()

    # 3. Fill missing names with "Unknown"
    df['full_name'] = df['full_name'].fillna('Unknown')

    print("Data transformation complete.")
    return df

def load_data(df, db_name='sales_data.db'):
    print(f"Loading data into {db_name}...")
    
    # Create connection to SQLite database
    engine = create_engine(f'sqlite:///{db_name}')
    
    # Save to SQL
    df.to_sql('transactions', engine, index=False, if_exists='replace')
    
    print("Data loaded successfully!")

# --- THIS PART WAS FIXED (Un-indented) ---
if __name__ == "__main__":
    # Step 1: Extract
    # Make sure you have created 'raw_data.csv' first!
    try:
        raw_df = extract_data('raw_data.csv')

        # Step 2: Transform
        clean_df = transform_data(raw_df)

        # Step 3: Load
        load_data(clean_df)
        
    except FileNotFoundError:
        print("Error: 'raw_data.csv' not found. Please create the file first.")