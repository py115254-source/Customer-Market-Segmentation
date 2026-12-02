import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "feature_engineered.csv"

df = pd.read_csv(DATA_PATH)

# Select features for clustering
features = [
    "Income",
    "Total_Spending",
    "Total_Purchases",
    "Household_Size",
    "Recency"
]

X = df[features]

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("Feature Selection Completed!")
print("Selected Features:", features)
print("Scaled Data Shape:", X_scaled.shape)
print("\nFirst 5 Scaled Records:")
print(X_scaled[:5])
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Elbow Method
inertia_values = []

for k in range(2, 11):
    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    kmeans.fit(X_scaled)
    inertia_values.append(kmeans.inertia_)

# Plot Elbow Curve
plt.figure(figsize=(8, 5))
plt.plot(range(2, 11), inertia_values, marker="o")

plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.xticks(range(2, 11))
plt.grid(True)

plt.tight_layout()
plt.savefig(BASE_DIR / "outputs" / "elbow_method.png")
plt.show()

print("Elbow Method Completed!")
from sklearn.metrics import silhouette_score

silhouette_scores = []

for k in range(2, 11):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled)

    score = silhouette_score(X_scaled, labels)
    silhouette_scores.append(score)

    print(f"K = {k}, Silhouette Score = {score:.4f}")

best_k = range(2, 11)[silhouette_scores.index(max(silhouette_scores))]
print("\nBest K according to Silhouette Score:", best_k)
final_kmeans = KMeans(n_clusters=2, random_state=42, n_init=10)

df["Cluster"] = final_kmeans.fit_predict(X_scaled)

OUTPUT_PATH = BASE_DIR / "data" / "processed" / "customer_segments.csv"
df.to_csv(OUTPUT_PATH, index=False)

print("\nFinal Clustering Completed!")
print("Number of Clusters:", df["Cluster"].nunique())
print("\nCustomer Distribution:")
print(df["Cluster"].value_counts().sort_index())
print("\nSaved:", OUTPUT_PATH)