from airflow.models.dag import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
  'owner': 'pmali00',
  'retries': 5,
  'retry_delay': timedelta(minutes=5)
}

def borders(stage):
  print('*' * 20, stage, '*' * 20)

def greet():
  print('Hello, World!')

def desc(ti):
  # name = ti.xcom_pull(task_ids='getName') # Pulling single parameter from another task

  first_name = ti.xcom_pull(task_ids='get_name', key='firstName') # Pulling first name from xcom
  last_name = ti.xcom_pull(task_ids='get_name', key='lastName') # Pulling last name from xcom
  age = ti.xcom_pull(task_ids='get_age', key='age') # Pulling age from xcom

  print(f"My name is {first_name} {last_name} and I am {age} years old.")

# Function to push name to XCom
def get_name(ti):
  ti.xcom_push(key='firstName', value='Prathamesh')
  ti.xcom_push(key='lastName', value='Mali')

# Function to push age to XCom
def get_age(ti):
  ti.xcom_push(key='age', value=23)

with DAG(
  dag_id='pythonOpDagv5',
  default_args=default_args,
  schedule_interval='@daily',
  start_date=datetime(2025, 8, 11),
) as dag:
  
  task1 = PythonOperator(
    task_id='start',
    python_callable=borders,
    op_kwargs={'stage': 'start'} # arguments to the function "borders"
  )

  task2 = PythonOperator(
    task_id='greet',
    python_callable=greet,
  )

  # Task to push name to XCom
  task3 = PythonOperator(
    task_id='get_name',
    python_callable=get_name
  )

  # Task to push age to XCom
  task4 = PythonOperator(
    task_id='get_age',
    python_callable=get_age
  )

  task5 = PythonOperator(
    task_id='content',
    python_callable=desc
    # op_kwargs={'age': 23} # arguments to the function "desc"
  )

  task6 = PythonOperator(
    task_id='end',
    python_callable=borders,
    op_kwargs={'stage': 'end'} # arguments to the function "borders"
  )

  task1 >> task2 >> [task3, task4] >> task5 >> task6
