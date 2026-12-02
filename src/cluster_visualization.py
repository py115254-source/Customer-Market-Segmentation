import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "customer_segments.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# 1. Customer Distribution
plt.figure(figsize=(7, 5))
df["Cluster"].value_counts().sort_index().plot(
    kind="bar", color=["skyblue", "orange"]
)
plt.title("Customer Distribution by Cluster")
plt.xlabel("Customer Cluster")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "cluster_distribution.png")
plt.show()

# 2. Average Spending Comparison
spending = df.groupby("Cluster")["Total_Spending"].mean()

plt.figure(figsize=(7, 5))
spending.plot(kind="bar", color=["skyblue", "orange"])
plt.title("Average Spending by Customer Cluster")
plt.xlabel("Customer Cluster")
plt.ylabel("Average Spending")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "cluster_spending.png")
plt.show()

print("Cluster Visualization Completed!")
print("Graphs saved in outputs folder.")