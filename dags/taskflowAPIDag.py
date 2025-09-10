from airflow.decorators import dag, task
from datetime import datetime, timedelta

default_args = {
  'owner': 'pmali00',
  'retries': 5,
  'retry_delay': timedelta(minutes=5)
}

@dag(
    dag_id='taskflowAPIDagV2',
    default_args=default_args,
    schedule_interval='@daily',
    start_date=datetime(2025, 8, 13),
)
def hello_world_etl():
  @task(multiple_outputs=True)  # Allows returning multiple outputs
  def get_name():
    return {"first_name": "Prathamesh", "last_name": "Mali"}

  @task()
  def get_age():
    return 23
  
  @task()
  def greet(first_name, last_name, age):
    print(f"Hello world! My name is {first_name} {last_name} and I am {age} years old.")
  
  name_dict = get_name()
  age = get_age()
  greet(name_dict["first_name"], name_dict['last_name'], age)

greetTI = hello_world_etl()
