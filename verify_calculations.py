import pandas as pd
import numpy as np

def verify_logic():
    print("Loading raw data...")
    try:
        df_raw = pd.read_csv("data/indian_retail_tier2_tier3.csv")
    except FileNotFoundError:
        print("Error: Raw data file not found.")
        return

    # Filter for Nagpur as an example (since the user likely saw Nagpur's data)
    # We can also check which city matches the revenue ~529k
    
    cities = df_raw['StoreCity'].unique()
    
    print(f"\nAnalyzing Data for all cities to find the match for Revenue ~529,602...")
    print("-" * 80)
    print(f"{'City':<15} | {'True Revenue':<15} | {'True Avg Txn':<15} | {'Dash Avg Txn':<15} | {'Products':<10}")
    print("-" * 80)

    for city in cities:
        city_df = df_raw[df_raw['StoreCity'] == city]
        
        # 1. True Metrics (from raw individual transactions)
        true_revenue = city_df['TotalPrice'].sum()
        true_avg_txn = city_df['TotalPrice'].mean()
        num_products = city_df['ProductID'].nunique()
        
        # 2. Dashboard Logic Simulation
        # The ETL aggregates by City + Product first
        etl_agg = city_df.groupby('ProductID').agg(
            Total_Sales=('TotalPrice', 'sum'),
            Avg_Sales=('TotalPrice', 'mean')
        ).reset_index()
        
        # The Dashboard then aggregates the ETL results
        dash_revenue = etl_agg['Total_Sales'].sum()
        # ERROR IN DASHBOARD LOGIC: It takes the mean of the averages
        dash_avg_txn = etl_agg['Avg_Sales'].mean()
        
        print(f"{city:<15} | {true_revenue:,.2f}        | {true_avg_txn:,.2f}        | {dash_avg_txn:,.2f}        | {num_products:<10}")

if __name__ == "__main__":
    verify_logic()
