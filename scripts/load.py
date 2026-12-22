from sqlalchemy import create_engine

def load(df):

    print("\n===== Loading Data into SQLite =====")

    # Create SQLite database
    engine = create_engine("sqlite:///database/sales.db")

    # Load dataframe into SQL table
    df.to_sql(
        "retail_sales",
        engine,
        if_exists="replace",
        index=False
    )

    print("✅ Data loaded successfully into SQLite.")