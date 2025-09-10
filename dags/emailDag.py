from airflow import DAG
from airflow.operators.email import EmailOperator
from datetime import datetime

default_args = {
    'owner': 'airflow',
    'email': ['malipratham16@gmail.com'],
    'email_on_failure': True,
    'email_on_retry': False,
}

with DAG(
    'email_example',
    default_args=default_args,
    description='Test email alert',
    schedule_interval=None,
    start_date=datetime(2025, 9, 10),
    catchup=False,
) as dag:

    send_email = EmailOperator(
        task_id='send_email',
        to='prathameshm.cs21@rvce.edu.in',
        subject='Airflow Email Test',
        html_content='<h3>Email sent from Airflow!</h3>',
    )
