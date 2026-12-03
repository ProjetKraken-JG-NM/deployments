from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG
from airflow.sdk.definitions.template import literal

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:b2a7ec241833156cd0ac2a0757572e36ea300192'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/projetkraken-jg-nm/kraken-bootstrap:b2a7ec241833156cd0ac2a0757572e36ea300192@sha256:faba379c74311f745a35c3a79ed65677a008359e38cf820a00d9fdba98b536a5',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment=literal({}),
    )
