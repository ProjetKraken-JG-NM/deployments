from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG
from airflow.sdk.definitions.template import literal

with DAG(
    dag_id='kraken-sample-notebook-from-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:1c9c677391e07b1851547a023d3e69e63625cfbd'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/projetkraken-jg-nm/kraken-sample-notebook-from:1c9c677391e07b1851547a023d3e69e63625cfbd@sha256:9a86e2990d0c831cbfc43b6d69b349911090bc62abbea0d16315747bc5af4938',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment=literal({}),
    )
