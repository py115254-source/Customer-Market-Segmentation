import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_marketing_campaign.csv"

df = pd.read_csv(DATA_PATH)

# Calculate total spending
spending_columns = [
    "MntWines",
    "MntFruits",
    "MntMeatProducts",
    "MntFishProducts",
    "MntSweetProducts",
    "MntGoldProds"
]

df["Total_Spending"] = df[spending_columns].sum(axis=1)

# Income Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Income"], bins=30)
plt.title("Customer Income Distribution")
plt.xlabel("Income")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(BASE_DIR / "outputs" / "income_distribution.png")
plt.show()

# Spending Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Total_Spending"], bins=30)
plt.title("Customer Spending Distribution")
plt.xlabel("Total Spending")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(BASE_DIR / "outputs" / "spending_distribution.png")
plt.show()

print("Visualizations saved successfully!")