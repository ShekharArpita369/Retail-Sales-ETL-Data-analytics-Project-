import pandas as pd

def transform(df):

    print("\n===== Transforming Data =====")

    # 1. Remove duplicate rows
    duplicate_count = df.duplicated().sum()
    print(f"Duplicate rows before cleaning: {duplicate_count}")

    df = df.drop_duplicates()

    # 2. Check missing values
    print("\nMissing values before cleaning:")
    print(df.isnull().sum())

    # 3. Clean Sales column
    # Convert to string, remove '$' and ',' if present
    df["Sales"] = (
        df["Sales"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )

    # Convert Sales to numeric
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

    # Fill missing Sales with the median
    df["Sales"] = df["Sales"].fillna(df["Sales"].median())

    # 4. Convert date columns
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    # 5. Create new columns
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.month
    df["Shipping Days"] = (
        df["Ship Date"] - df["Order Date"]
    ).dt.days

    # Fill missing Ship Mode
    df["Ship Mode"] = df["Ship Mode"].fillna("Unknown")

# Fill missing Category
    df["Category"] = df["Category"].fillna("Unknown")

# Fill missing Postal Code
    df["Postal Code"] = df["Postal Code"].fillna(0)

# Fill missing Profit with median
    df["Profit"] = df["Profit"].fillna(df["Profit"].median())

    print("\nMissing values after cleaning:")
    print(df.isnull().sum())

    # Standardize Category values
    df["Category"] = df["Category"].str.strip()

    df["Category"] = df["Category"].replace({
    "office supplies": "Office Supplies",
    "Offcie Supplies": "Office Supplies",
    "technology": "Technology",
    "Tech": "Technology",
    "furniture": "Furniture",
    "Furnitures": "Furniture"
})

    print("\nTransformation completed successfully.")
    df.to_csv("data/clean_sales.csv", index=False)

    return df