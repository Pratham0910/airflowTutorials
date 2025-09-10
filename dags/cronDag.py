from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.bash import BashOperator

default_args = {
  'owner': 'pmali00',
  'retries': 5,
  'retry_delay': timedelta(minutes=5)
}

with DAG(
  dag_id='cronDagV02',
  default_args=default_args,
  # schedule_interval='@daily',
  schedule_interval='0 0 * * *',
  start_date=datetime(2025, 8, 11),
) as dag:
  task1 = BashOperator(
    task_id = 'print_date',
    bash_command = 'echo HELLO WORLD!!!!'
  )

  task1