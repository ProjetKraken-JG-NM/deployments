from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:4fa7865960f02f17c97beaf0d4db4135c1526929'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/jgbry/kraken-bootstrap@sha256:25760b0e3f489725d3ee13365985da7cb3065a425ff054a9bc4e147f80d7a86c',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
