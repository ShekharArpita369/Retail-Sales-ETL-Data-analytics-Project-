import pandas as pd

# Load the dataset
df = pd.read_csv("data/Superstore_Pandas_Project.csv")

# Display the first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Shape of the dataset
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nColumns:")
print(df.columns)

# Data types and null values
print("\nDataset Information:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Summary statistics
print("\nSummary Statistics:")
print(df.describe(include="all"))