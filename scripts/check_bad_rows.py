import pandas as pd

df = pd.read_csv("data/clean_sales.csv")

# Find rows where Sales is not numeric
bad_rows = df[pd.to_numeric(df["Sales"], errors="coerce").isna()]

print("Number of bad rows:", len(bad_rows))

print("\nBad rows:")
print(bad_rows[["Row ID", "Product Name", "Sales"]].head(20))