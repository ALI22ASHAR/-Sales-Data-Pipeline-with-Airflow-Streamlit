from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

sys.path.append(os.path.abspath("scripts"))

from scripts.extract import extract_data
from scripts.transform import transform_data
from scripts.load import load_data

default_args = {
    "owner": "Ali",
    "start_date": datetime(2026,3,26),
    "retries": 1,
    "retry_delay": timedelta(minutes=2)

}
with DAG(
    dag_id = "sales_data_pipeline",
    default_args=default_args,
    schedule_interval="@daily",
    schedule_interval='*/2 * * * *',  # ⏰ every 2 minutes (for testing)
    catchup=False,

) as dag:
    extract_task = PythonOperator(
        task_id="extract_data",
        python_callable=extract_data,
    )
    
    transform_task = PythonOperator(
        task_id="transform_data",
        python_callable=transform_data,
    )
    
    load_task = PythonOperator(
        task_id="load_data",
        python_callable=load_data,
    )
    
    extract_task >> transform_task >> load_task