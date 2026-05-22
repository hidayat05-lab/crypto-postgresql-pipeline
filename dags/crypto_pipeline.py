from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta

from include.extract.crypto_extract import extract_crypto_data
from include.transform.crypto_transform import transform_crypto_data
from include.load.crypto_load_staging import load_crypto_data
from include.load.crypto_load_final import load_final_upsert

default_args = {
    "owner": "rizki",
    "retries": 3,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="crypto_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["crypto", "etl", "portfolio"],
    default_args=default_args,


) as dag:

    extract_task = PythonOperator(
        task_id="extract_data",
        python_callable=extract_crypto_data
    )

    transform_task = PythonOperator(
        task_id="transform_data",
        python_callable=transform_crypto_data
    )

    load_staging_task = PythonOperator(
        task_id="load_staging",
        python_callable=load_crypto_data,
    )

    load_task = PythonOperator(
        task_id="load_data",
        python_callable=load_final_upsert,
    )

    extract_task >> transform_task >> load_staging_task >> load_task
