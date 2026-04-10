from datetime import datetime, timedelta
from airflow import DAG
from docker.types import Mount

from airflow.operators.python_operator import PythonOperator
from airflow.operators.bash import BashOperator

from airflow.providers.docker.operators.docker import DockerOperator
import subprocess

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
}


def run_etl_script():
    script_path = "/opt/airflow/etl_script/etl_script.py"
    result = subprocess.run(["python", script_path],
                            capture_output=True, text=True)
    if result.returncode != 0:
        raise Exception(f"Script failed with error: {result.stderr}")
    else:
        print(result.stdout)


dag = DAG(
    'etl_and_dbt',
    default_args=default_args,
    description='An etl workflow with dbt',
    start_date=datetime(2023, 10, 3),
    catchup=False,
)

t1 = PythonOperator(
    task_id='run_etl_script',
    python_callable=run_etl_script,
    dag=dag,
)

t2 = DockerOperator(
    task_id='dbt_run',
    image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
    command=[
        "run",
        "--profiles-dir",
        "/root",
        "--project-dir",
        "/opt/dbt",
        "--full-refresh"
    ],
    auto_remove=True,
    docker_url="unix://var/run/docker.sock",
    network_mode="custom_etl_project_etl_network",
    mount_tmp_dir=False,
    mounts=[
        Mount(source='/home/mubarak/projects/Data_Engineering/custom_etl_project/custom_postgres',
              target='/opt/dbt', type='bind'),
        Mount(source='/home/mubarak/.dbt', target='/root', type='bind'),
    ],
    dag=dag
)

t1 >> t2