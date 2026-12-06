from airflow import DAG
from airflow.providers.google.cloud.operators.dataflow import DataflowStartPythonJobOperator
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "start_date": datetime(2026, 1, 1),
    "retries": 1
}

with DAG(
    dag_id="youtube_realtime_pipeline",
    schedule_interval="@hourly",
    default_args=default_args, 
    catchup=False
) as dag:

    start_producer = BashOperator(
        task_id="start_youtube_producer",
        bash_command="python /home/airflow/gcs/dags/youtube_to_pubsub.py"
    )

    start_dataflow = DataflowStartPythonJobOperator(
        task_id="start_dataflow",
        py_file="gs://your-bucket/pubsub_to_bigquery.py",
        options={
            "project": "your-gcp-project",
            "region": "us-central1",
            "temp_location": "gs://your-bucket/temp",
            "staging_location": "gs://your-bucket/staging",
            "streaming": True
        }
    )

    start_producer >> start_dataflow
