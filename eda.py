import os
import pandas as pd
import matplotlib.pyplot as plt
from Data import CSV_PATH, TARGET

def main_eda(path=CSV_PATH, target=TARGET):
    df = pd.read_csv(path)

    print(f"Examples: {len(df)}")
    print(f"Input features: {df.shape[1] - 1}")
    print("\nColumn types:")
    print(df.dtypes.to_string())
