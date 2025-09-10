from airflow.models import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
default_args={
      'owner': 'airflow',
      'retries': 1,
      'retry_delay': timedelta(minutes=5),
  }

with DAG(
  dag_id='firstDagV4',
  default_args=default_args,
  schedule_interval='@daily',
  start_date=datetime(2025, 8, 10),
  catchup=False,
  tags=['example'],
) as dag:

    task1 = BashOperator(
        task_id='task1',
        bash_command='echo hello world from task1',
    )

    task2 = BashOperator(
        task_id='task2',
        bash_command='echo hello second world from task2',
    )

    task3 = BashOperator(
        task_id="task3",
        bash_command="echo hello world from task3",
    )

    # task dependency method 1
    # task1.set_downstream(task2)
    # task1.set_downstream(task3)

    # task dependency method 2
    task1 >> task2
    task1 >> task3

    # task dependency method 3
    # task1 >> [task2, task3]
    