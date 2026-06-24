import pandas as pd
from sklearn.datasets import load_iris

# 1. Load the dataset into a Pandas DataFrame
iris = load_iris()
# Create the DataFrame with the actual data and column names
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
# Add the target class (species name) as a new column so we can count it later
df['class'] = iris.target_names[iris.target]

# 2. Display the first five records
print("2. First five records:")
print(df.head())
print("-" * 40)

# 3. Find the number of rows and columns
print("3. Number of rows and columns (Shape):")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
print("-" * 40)

# 4. Display column names
print("4. Column names:")
print(df.columns.tolist())
print("-" * 40)

# 5. Check for missing values
print("5. Missing values in each column:")
print(df.isnull().sum())
print("-" * 40)

# 6. Generate summary statistics using describe()
print("6. Summary statistics:")
print(df.describe())
print("-" * 40)

# 7. Find the number of samples belonging to each class
print("7. Number of samples in each class:")
print(df['class'].value_counts())