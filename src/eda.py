import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_marketing_campaign.csv"

df = pd.read_csv(DATA_PATH)

print("EXPLORATORY DATA ANALYSIS")
print("-" * 40)

print("\nDataset Shape:")
print(df.shape)

print("\nStatistical Summary:")
print(df.describe())

print("\nCustomer Education:")
print(df["Education"].value_counts())

print("\nMarital Status:")
print(df["Marital_Status"].value_counts())

print("\nAverage Income:")
print(df["Income"].mean())

print("\nAverage Spending:")
print(
    df[
        [
            "MntWines",
            "MntFruits",
            "MntMeatProducts",
            "MntFishProducts",
            "MntSweetProducts",
            "MntGoldProds",
        ]
    ].sum(axis=1).mean()
)