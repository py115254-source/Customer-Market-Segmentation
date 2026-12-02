\# Customer Market Segmentation Using K-Means Clustering



\## 1. Project Overview



Customer Market Segmentation is a Machine Learning project that uses the K-Means Clustering algorithm to group customers based on their income, spending habits, purchase behavior, household size, and recency.



The main objective is to identify different customer segments and understand their purchasing patterns. This analysis can help businesses improve customer targeting, develop marketing strategies, and make data-driven decisions.



\## 2. Project Objectives



\- Analyze customer purchasing behavior.

\- Perform data cleaning and preprocessing.

\- Explore customer data using Exploratory Data Analysis (EDA).

\- Create meaningful features from existing data.

\- Apply K-Means Clustering to segment customers.

\- Evaluate clustering performance using the Elbow Method and Silhouette Score.

\- Visualize and interpret customer segments.



\## 3. Dataset Description



The project uses a Customer Marketing Campaign dataset containing:



\- Total Records: 2,240

\- Original Columns: 29

\- Missing Values: 24 (in Income)

\- Duplicate Records: 0



The dataset includes customer information such as:



\- Income and education

\- Marital status and household details

\- Product spending patterns

\- Web, catalog, and store purchases

\- Marketing campaign responses

\- Customer recency



\## 4. Technologies and Libraries Used



| Technology | Purpose |

|---|---|

| Python | Programming language |

| Pandas | Data manipulation and analysis |

| NumPy | Numerical operations |

| Matplotlib | Data visualization |

| Scikit-learn | Data preprocessing and clustering |

| VS Code | Development environment |

| Git \& GitHub | Version control |



\## 5. Project Folder Structure



```text

Customer-Market-Segmentation/

│

├── data/

│   ├── raw/

│   │   └── marketing\_campaign.csv

│   └── processed/

│       ├── cleaned\_marketing\_campaign.csv

│       ├── feature\_engineered.csv

│       └── customer\_segments.csv

│

├── notebooks/

│

├── src/

│   ├── data\_loader.py

│   ├── data\_quality.py

│   ├── data\_cleaning.py

│   ├── eda.py

│   ├── visualization.py

│   ├── feature\_engineering.py

│   ├── clustering.py

│   ├── cluster\_analysis.py

│   └── cluster\_visualization.py

│

├── outputs/

│   ├── income\_distribution.png

│   ├── spending\_distribution.png

│   ├── elbow\_method.png

│   ├── cluster\_distribution.png

│   └── cluster\_spending.png

│

├── reports/

├── requirements.txt

└── README.md

```



\## 6. Project Workflow



The project follows these major steps:



1\. Data Loading

2\. Data Quality Checking

3\. Data Cleaning and Preprocessing

4\. Exploratory Data Analysis (EDA)

5\. Feature Engineering

6\. Feature Selection

7\. Feature Standardization

8\. Optimal Cluster Selection

9\. K-Means Clustering

10\. Cluster Analysis

11\. Data Visualization



\## 7. Data Cleaning and Preprocessing



\- Loaded the customer marketing dataset using Pandas.

\- Identified missing values and duplicate records.

\- Replaced missing Income values with the median.

\- Removed duplicate records.

\- Verified that the cleaned dataset contained no missing values or duplicate records.



Final cleaned dataset shape: \*\*2240 × 29\*\*



\## 8. Exploratory Data Analysis (EDA)



Performed exploratory data analysis to understand customer characteristics and purchasing patterns.



The analysis included:



\- Dataset structure and summary statistics.

\- Customer education and marital status distribution.

\- Average customer income.

\- Average customer spending.

\- Income distribution visualization.

\- Total spending distribution visualization.



\## 9. Feature Engineering



Created four new features from the existing dataset:



| Feature | Description |

|---|---|

| Total\_Spending | Total spending across all product categories |

| Total\_Purchases | Total purchases across different channels and deals |

| Household\_Size | Total household members |

| Total\_Campaigns\_Accepted | Number of marketing campaigns accepted |



The feature-engineered dataset contains \*\*2240 records and 33 columns\*\*.



\## 10. Feature Selection and Standardization



Selected five important features for clustering:



1\. Income

2\. Total\_Spending

3\. Total\_Purchases

4\. Household\_Size

5\. Recency



Applied StandardScaler to standardize the selected features so that differences in feature scales do not disproportionately affect clustering.



Scaled dataset shape: \*\*2240 × 5\*\*



\## 11. K-Means Clustering Algorithm



K-Means is an unsupervised Machine Learning algorithm that divides data into groups called clusters based on similarity.



The algorithm works by:



1\. Selecting the number of clusters (K).

2\. Initializing cluster centroids.

3\. Assigning each customer to the nearest centroid.

4\. Updating centroids based on assigned customers.

5\. Repeating the process until the clusters stabilize.



\## 12. Optimal Number of Clusters



\### Elbow Method



The Elbow Method was used to examine different cluster counts by comparing their inertia values.



\### Silhouette Score



Silhouette Score was used to evaluate cluster separation and consistency.



The evaluation results were:



| Number of Clusters (K) | Silhouette Score |

|---|---:|

| 2 | 0.3684 |

| 3 | 0.2813 |

| 4 | 0.2615 |

| 5 | 0.2661 |

| 6 | 0.2621 |

| 7 | 0.2667 |

| 8 | 0.2723 |

| 9 | 0.2691 |

| 10 | 0.2775 |



Based on the highest Silhouette Score among the tested values, \*\*K = 2\*\* was selected for the final clustering model.



\## 13. Cluster Analysis and Interpretation



The final K-Means model identified two customer segments.



\### Cluster 0 – High-Value Customers



\- Number of Customers: 1,011

\- Average Income: 70,822.99

\- Average Spending: 1,165.62

\- Average Purchases: 21.57



These customers have comparatively higher income and spending levels. They represent an important customer segment for targeted marketing strategies.



\### Cluster 1 – Low-Spending Customers



\- Number of Customers: 1,229

\- Average Income: 36,949.57

\- Average Spending: 145.28

\- Average Purchases: 9.34



These customers have comparatively lower income and spending levels. Businesses can study their purchasing preferences to improve engagement and marketing campaigns.



\## 14. Data Visualizations



The project generates the following visualizations:



\### Income Distribution



!\[Income Distribution](outputs/income\_distribution.png)



\### Spending Distribution



!\[Spending Distribution](outputs/spending\_distribution.png)



\### Elbow Method



!\[Elbow Method](outputs/elbow\_method.png)



\### Customer Distribution by Cluster



!\[Customer Distribution](outputs/cluster\_distribution.png)



\### Average Spending by Cluster



!\[Average Spending](outputs/cluster\_spending.png)



\## 15. Final Project Results



| Metric | Result |

|---|---:|

| Total Customers | 2,240 |

| Original Features | 29 |

| Engineered Features | 4 |

| Selected Features | 5 |

| Optimal Clusters | 2 |

| Silhouette Score | 0.3684 |

| Cluster 0 Customers | 1,011 |

| Cluster 1 Customers | 1,229 |



The project successfully identified two customer segments with different income, spending, and purchasing patterns.



\## 16. How to Install and Run the Project



\### Step 1: Clone the Repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### Step 2: Navigate to the Project Folder



```bash

cd Customer-Market-Segmentation

```



\### Step 3: Create a Virtual Environment



```bash

python -m venv .venv

```



\### Step 4: Activate the Environment



For Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



\### Step 5: Install Required Libraries



```bash

pip install -r requirements.txt

```



\### Step 6: Run the Project



Execute the Python files from the project root in the appropriate workflow order:



```bash

python src/data\_loader.py

python src/data\_quality.py

python src/data\_cleaning.py

python src/eda.py

python src/visualization.py

python src/feature\_engineering.py

python src/clustering.py

python src/cluster\_analysis.py

python src/cluster\_visualization.py

```



Make sure the dataset is available inside `data/raw/` before running the scripts.



\## 17. Future Improvements



\- Experiment with additional clustering algorithms such as DBSCAN and Hierarchical Clustering.

\- Improve cluster quality through feature selection and parameter tuning.

\- Develop an interactive customer segmentation dashboard.

\- Explore additional customer behavior patterns.

\- Use customer segments to support targeted marketing strategies.



\## 18. Conclusion



This project demonstrates the application of unsupervised Machine Learning for customer segmentation using the K-Means Clustering algorithm.



By analyzing customer income, spending habits, purchase behavior, household size, and recency, the project identifies two distinct customer groups.



The results can help businesses better understand customer behavior and make informed marketing decisions.



\---



\*\*Project:\*\* Customer Market Segmentation Using K-Means Clustering  

\*\*Language:\*\* Python  

\*\*Algorithm:\*\* K-Means Clustering  

\*\*Evaluation:\*\* Elbow Method and Silhouette Score

