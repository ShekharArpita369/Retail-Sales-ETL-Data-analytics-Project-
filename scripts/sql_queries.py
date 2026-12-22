import sqlite3
import pandas as pd

# Connect to SQLite
conn = sqlite3.connect("database/sales.db")

queries = {
    "1. Total Sales by Category": """
        SELECT Category,
               ROUND(SUM(Sales),2) AS Total_Sales
        FROM retail_sales
        GROUP BY Category
        ORDER BY Total_Sales DESC;
    """,

    "2. Top 10 Cities by Sales": """
        SELECT City,
               ROUND(SUM(Sales),2) AS Total_Sales
        FROM retail_sales
        GROUP BY City
        ORDER BY Total_Sales DESC
        LIMIT 10;
    """,

    "3. Average Profit by Region": """
        SELECT Region,
               ROUND(AVG(Profit),2) AS Avg_Profit
        FROM retail_sales
        GROUP BY Region;
    """,

    "4. Monthly Sales": """
        SELECT Year,
               Month,
               ROUND(SUM(Sales),2) AS Monthly_Sales
        FROM retail_sales
        GROUP BY Year, Month
        ORDER BY Year, Month;
    """,

    "5. Top 10 Products": """
        SELECT [Product Name],
               ROUND(SUM(Sales),2) AS Total_Sales
        FROM retail_sales
        GROUP BY [Product Name]
        ORDER BY Total_Sales DESC
        LIMIT 10;
    """
}

for title, query in queries.items():

    print("\n" + "="*70)
    print(title)
    print("="*70)

    result = pd.read_sql(query, conn)

    print(result)

conn.close()