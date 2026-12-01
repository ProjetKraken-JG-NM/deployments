# deployments

Dépôt des DAGs Airflow pour Kraken (synchronisation via git-sync).

## Contenu

- `dags/` — DAGs chargés par Airflow

## Rollback

Après une mise à jour, revenir en arrière avec `git revert` sur le commit de déploiement, puis laisser Airflow recharger le DAG restauré.
