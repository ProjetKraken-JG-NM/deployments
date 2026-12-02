from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:b20fc1f1b3942b96ed3a9145907a02f8ad912e31'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/jgbry/kraken-bootstrap@sha256:69571d4d1a2e08f07eaed7cd76b4126da9084c4428bb29a1d0743bf830eee4bf',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
