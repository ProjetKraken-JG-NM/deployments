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
    tags=["kraken", 'commit:86ef120966e43b2f7779f8070e474fa834c8f899'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/projetkraken-jg-nm/kraken-sample-dbt:86ef120966e43b2f7779f8070e474fa834c8f899@sha256:10dea8acb60c39948eb65c771664c061379bafe058bbf12ba9242969784d8c8a',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment=literal({}),
    )
