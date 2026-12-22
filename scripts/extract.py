import pandas as pd

def extract():
    """
    Reads the retail sales dataset.
    Returns a pandas DataFrame.
    """

    df = pd.read_csv("data/Superstore_Pandas_Project.csv")

    print("✅ Dataset loaded successfully.")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    return df