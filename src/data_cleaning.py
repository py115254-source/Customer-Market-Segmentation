import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "raw" / "marketing_campaign.csv"

df = pd.read_csv(DATA_PATH)

# Handle missing Income values
df["Income"] = df["Income"].fillna(df["Income"].median())

# Remove duplicate records
df = df.drop_duplicates()

print("Data Cleaning Completed!")
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())
print("Final Dataset Shape:", df.shape)

# Save cleaned dataset
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = OUTPUT_DIR / "cleaned_marketing_campaign.csv"
df.to_csv(OUTPUT_PATH, index=False)

print("Cleaned dataset saved at:", OUTPUT_PATH)