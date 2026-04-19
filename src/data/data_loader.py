# src/data/data_loader.py

import pandas as pd

def load_data(path="data/synthetic/employee_synthetic.csv"):
    try:
        df = pd.read_csv(path)
        print(f"✅ Data loaded from {path}")
        return df
    except FileNotFoundError:
        print("❌ File not found. Please check the path.")
        return None