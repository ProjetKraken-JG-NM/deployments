from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG
from airflow.sdk.definitions.template import literal

with DAG(
    dag_id='kraken-sample-dbt-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:4fa17dbdc8325dd0b836c039c89b457f5f5be924'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/projetkraken-jg-nm/kraken-sample-dbt:4fa17dbdc8325dd0b836c039c89b457f5f5be924@sha256:c1d705f4856a3de2ea2cc64b597e93eace3e290990c773453396b71bd9e2a42b',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment=literal({}),
    )
