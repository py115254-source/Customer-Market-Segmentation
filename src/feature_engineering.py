import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_marketing_campaign.csv"

df = pd.read_csv(DATA_PATH)

# 1. Total Spending
spending_columns = [
    "MntWines",
    "MntFruits",
    "MntMeatProducts",
    "MntFishProducts",
    "MntSweetProducts",
    "MntGoldProds"
]

df["Total_Spending"] = df[spending_columns].sum(axis=1)

# 2. Total Purchases
purchase_columns = [
    "NumWebPurchases",
    "NumCatalogPurchases",
    "NumStorePurchases",
    "NumDealsPurchases"
]

df["Total_Purchases"] = df[purchase_columns].sum(axis=1)

# 3. Household Size
df["Household_Size"] = df["Kidhome"] + df["Teenhome"] + 1

# 4. Total Accepted Campaigns
campaign_columns = [
    "AcceptedCmp1",
    "AcceptedCmp2",
    "AcceptedCmp3",
    "AcceptedCmp4",
    "AcceptedCmp5"
]

df["Total_Campaigns_Accepted"] = df[campaign_columns].sum(axis=1)

# Save feature-engineered dataset
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "feature_engineered.csv"

df.to_csv(OUTPUT_PATH, index=False)

print("Feature Engineering Completed!")
print("New Dataset Shape:", df.shape)
print("\nNew Features:")
print(df[[
    "Total_Spending",
    "Total_Purchases",
    "Household_Size",
    "Total_Campaigns_Accepted"
]].head())

print("\nSaved:", OUTPUT_PATH)