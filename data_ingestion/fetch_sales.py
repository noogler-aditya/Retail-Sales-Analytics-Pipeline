import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_mock_data(num_rows=1000):
    """Generates synthetic retail sales data."""
    print("Generating mock data...")
    
    # Seed for reproducibility
    np.random.seed(42)
    
    # Generate Dates
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=np.random.randint(0, 365)) for _ in range(num_rows)]
    
    # Cities (Tier 2 & 3 Indian Cities)
    cities = ["Nagpur", "Indore", "Coimbatore", "Patna", "Jaipur", "Lucknow", "Surat", "Bhopal", "Vadodara", "Visakhapatnam"]
    
    # Products
    products = [f"PROD_{i:03d}" for i in range(1, 51)]
    
    data = {
        "TransactionDate": [d.strftime("%Y-%m-%d") for d in dates],
        "ProductID": np.random.choice(products, num_rows),
        "StoreCity": np.random.choice(cities, num_rows),
        "TotalPrice": np.round(np.random.uniform(100, 5000, num_rows), 2),
        "Item_Visibility": np.random.uniform(0.01, 0.1, num_rows),
        "Item_Weight": np.round(np.random.uniform(5, 25, num_rows), 2)
    }
    
    df = pd.DataFrame(data)
    return df

def save_data(df, filename="indian_retail_tier2_tier3.csv"):
    """Saves the dataframe to the data directory."""
    # Determine the project root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    data_dir = os.path.join(project_root, "data")
    
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        
    file_path = os.path.join(data_dir, filename)
    df.to_csv(file_path, index=False)
    print(f"✅ Data saved to {file_path}")

if __name__ == "__main__":
    df = generate_mock_data(2000)
    save_data(df)
