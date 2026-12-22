from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "Udhith",
    "start_date": datetime(2025, 1, 1),
    "retries": 1
}

with DAG(
    dag_id="retail_sales_etl_pipeline",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
    description="Retail Sales ETL Pipeline",
) as dag:

    extract = BashOperator(
        task_id="extract_data",
        bash_command="python scripts/test_extract.py"
    )

    transform = BashOperator(
        task_id="transform_data",
        bash_command="python scripts/test_transform.py"
    )

    load = BashOperator(
        task_id="load_database",
        bash_command="python scripts/test_load.py"
    )

    spark = BashOperator(
        task_id="spark_processing",
        bash_command="python scripts/spark_job.py"
    )

    extract >> transform >> load >> spark