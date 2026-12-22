
# Retail Sales ETL Pipeline

## Project Overview

An end-to-end **Retail Sales ETL Pipeline** designed to automate data extraction, transformation, loading, processing, and analysis using Python, Pandas, SQLite, Apache Spark (PySpark), and Apache Airflow.

The project processes raw retail sales data by cleaning and transforming datasets, handling missing values and duplicates, performing feature engineering, and loading the processed data into a SQLite database.

It also demonstrates SQL-based business analysis, distributed data processing using PySpark, workflow orchestration with Apache Airflow, and interactive business intelligence reporting through Power BI.

## Tech Stack

- **Programming Language:** Python
- **Data Processing:** Pandas, Apache Spark (PySpark)
- **Database:** SQLite, SQL
- **Workflow Orchestration:** Apache Airflow
- **Data Visualization:** Power BI
- **Version Control:** Git, GitHub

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
│   └── sql_queries.py
│
├── README.md
└── requirements.txt
```

## ETL Pipeline Workflow

The project follows a structured ETL process:

1. **Extract:** Import raw retail sales data from CSV files.
2. **Transform:** Clean and preprocess the dataset using Pandas.
3. **Data Quality:** Handle missing values, remove duplicate records, and validate data.
4. **Feature Engineering:** Create and prepare relevant features for analysis.
5. **Load:** Store the cleaned dataset in a SQLite database.
6. **SQL Analysis:** Execute SQL queries to extract meaningful business insights.
7. **Spark Processing:** Process retail sales data using Apache Spark (PySpark).
8. **Visualization:** Present key business metrics and trends through an interactive Power BI dashboard.

## Power BI Dashboard

The interactive dashboard provides insights into retail sales performance through the following KPIs and visualizations:

- Total Sales
- Total Profit
- Total Orders
- Average Shipping Days
- Sales by Category
- Sales by Region
- Monthly Sales Trends
- Top 10 Products
- Customer Segment Analysis

## Apache Airflow Workflow Orchestration

An Apache Airflow DAG is included to demonstrate the orchestration of the ETL workflow.

**Pipeline Execution Flow:**

```text
Extract → Transform → Load → Spark Processing
```

The DAG organizes the pipeline tasks into a defined execution sequence.

## Dashboard Preview

![Retail Sales Dashboard](dashboard/dashboard.png)

## Future Enhancements

- Migrate from SQLite to PostgreSQL for scalable database management.
- Containerize the application using Docker.
- Integrate AWS S3 for cloud-based data storage.
- Explore Apache Kafka for real-time data streaming.
- Implement CI/CD pipelines for automated testing and deployment.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ShekharArpita369/Retail-Sales-ETL-Data-analytics-Project-.git
```

### 2. Navigate to the Project Directory

```bash
cd Retail-Sales-ETL-Data-analytics-Project-
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the ETL Scripts

Execute the scripts in the appropriate sequence:

```bash
python scripts/extract.py
python scripts/transform.py
python scripts/load.py
```

**Note:** Configure the required database and Spark dependencies before running the complete pipeline. Apache Airflow and Power BI have their own setup requirements.

---

## Author

**Arpita Shekhar**

- GitHub: [@ShekharArpita369](https://github.com/ShekharArpita369)
- Project Repository: [Retail Sales ETL Pipeline](https://github.com/ShekharArpita369/Retail-Sales-ETL-Data-analytics-Project-)

