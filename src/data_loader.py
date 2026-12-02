import pandas as pd
from pathlib import Path

# Define project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define dataset path
DATA_PATH = BASE_DIR / "data" / "raw" / "marketing_campaign.csv"


def load_data():
    """Load customer marketing dataset."""
    df = pd.read_csv(DATA_PATH)

    print("Dataset loaded successfully!")
    print("Dataset Shape:", df.shape)

    return df


if __name__ == "__main__":
    df = load_data()
    print(df.head())