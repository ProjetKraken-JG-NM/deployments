from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG
from airflow.sdk.definitions.template import literal

with DAG(
    dag_id='kraken-sample-notebook-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:e65cc555e5bdecbd77c09f7bcb57062aacff627c'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/projetkraken-jg-nm/kraken-sample-notebook:e65cc555e5bdecbd77c09f7bcb57062aacff627c@sha256:54a19e0a41fd59e1a5d28334712e5ff13c341055154e7fb53af45112e35a87cd',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment=literal({}),
    )
