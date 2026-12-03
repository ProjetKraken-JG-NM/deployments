from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG
from airflow.sdk.definitions.template import literal

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:9ebec260acb3c227622b04a1fa078769a05b393f'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/jgbry/kraken-bootstrap:9ebec260acb3c227622b04a1fa078769a05b393f@sha256:ceed4c13ddcd1721f9f913bf67b98b417de990d245343b26b404e27d7fc3718d',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment=literal({}),
    )
