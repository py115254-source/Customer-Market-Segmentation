import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "customer_segments.csv"

df = pd.read_csv(DATA_PATH)

cluster_summary = df.groupby("Cluster").agg({
    "Income": "mean",
    "Total_Spending": "mean",
    "Total_Purchases": "mean",
    "Household_Size": "mean",
    "Recency": "mean"
}).round(2)

print("CUSTOMER CLUSTER ANALYSIS")
print(cluster_summary)

print("\nNumber of Customers in Each Cluster:")
print(df["Cluster"].value_counts().sort_index())