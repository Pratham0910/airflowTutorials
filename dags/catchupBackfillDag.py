from airflow import DAG
from datetime import datetime, timedelta
from airflow.operators.bash import BashOperator

default_args = {
  'owner': 'pmali00',
  'retries': 5,
  'retry_delay': timedelta(minutes=5)
}

with DAG(
  dag_id='catchupBackfillDagV02',
  default_args=default_args,
  schedule_interval='@daily',
  start_date=datetime(2025, 8, 10),
  catchup=False,  # Enable catchup
  tags=['example'],
) as dag:
  task1 = BashOperator(
    task_id = 'print_date',
    bash_command = 'echo HELLO WORLD!!!!'
  )

  task1

# command to run the backfills for a dag with given id between the start date (s) and the end date (e)
# airflow dags backfill catchupBackfillDagV02 -s 2025-08-10 -e 2025-08-14