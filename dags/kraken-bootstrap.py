from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:482d14bfa72de852769ae5f9859453e5b38c7ad3'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/jgbry/kraken-bootstrap:482d14bfa72de852769ae5f9859453e5b38c7ad3',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
