# Retail Sales ETL Pipeline

## Project Overview

This project demonstrates an end-to-end Retail Sales ETL (Extract, Transform, Load) pipeline built using Python, Pandas, SQLite, Apache Spark (PySpark), Apache Airflow, SQL, and Power BI.

The pipeline extracts retail sales data, cleans and transforms it, loads it into a SQLite database, performs SQL analysis, processes the data using Apache Spark, and visualizes business insights through an interactive Power BI dashboard.

---

## Tech Stack

- Python
- Pandas
- SQLite
- SQL
- Apache Spark (PySpark)
- Apache Airflow (DAG)
- Power BI
- Git
- GitHub

---

## Project Structure

```text
Retail-Sales-ETL/
│
├── airflow/
│   └── retail_sales_dag.py
│
├── dashboard/
│   ├── Retail_Sales_ETL_Dashboard.pbix
│   └── dashboard.png
│
├── data/
│   ├── Superstore_Pandas_Project.csv
│   └── clean_sales.csv
│
├── database/
│   └── sales.db
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── spark_job.py
│   ├── sql_queries.py
│
├── README.md
└── requirements.txt
```

---

## ETL Workflow

1. Extract data from CSV
2. Clean and transform the dataset
3. Handle missing values and duplicates
4. Perform feature engineering
5. Load cleaned data into SQLite
6. Execute SQL analysis
7. Process data using Apache Spark
8. Build an interactive Power BI dashboard

---

## Power BI Dashboard

The dashboard contains:

- Total Sales
- Total Profit
- Total Orders
- Average Shipping Days
- Sales by Category
- Sales by Region
- Monthly Sales Trend
- Top 10 Products
- Customer Segment Analysis

---

## Apache Airflow

An Apache Airflow DAG is included to demonstrate workflow orchestration.

Pipeline:

```
Extract → Transform → Load → Spark Processing
```

---

## Future Improvements

- PostgreSQL
- Docker
- AWS S3
- Apache Kafka
- CI/CD

## Dashboard Preview

![Retail Sales Dashboard](dashboard/dashboard.png)