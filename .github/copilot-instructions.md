# Project Guidelines

These instructions guide AI and teammates working in this workspace. Keep them concise, actionable, and kept up to date as the stack evolves.

## Code Style
- Python: Prefer PEP 8; keep `etl/` code Python 3.8-compatible (container base), but local tooling uses Python 3.12 (`env/`).
- SQL (dbt): Use Jinja templating and macros; keep transformations in `custom_postgres/models/**` and reusable logic in `custom_postgres/macros/**`.
- Avoid committing generated artifacts: `custom_postgres/target/**`, `custom_postgres/run/**`.

## Architecture
- Orchestration: Apache Airflow (`webserver`, `scheduler`) built from the repo Dockerfile.
- Datastores: `source_postgres` and `destination_postgres` (Docker services on `etl_network`).
- ELT: `etl/etl_script.py` uses `pg_dump` → `psql` to mirror data between Postgres instances.
- Transform: dbt project in `custom_postgres/` executed via Airflow `DockerOperator` using the official `dbt-postgres` image.
- Networking: Compose project network is `custom_etl_project_etl_network` (compose project name + `etl_network`). Use container service names (`source_postgres`, `destination_postgres`) and internal port `5432` for in-cluster connections.

## Build and Test
Prereqs: Docker + Docker Compose v2; optional local Python 3.12 venv (`env/`) with `dbt`.

- Start services (dev):
  ```bash
  docker compose up -d airflow_postgres init-airflow
  docker compose up -d webserver scheduler source_postgres destination_postgres
  ```
- Airflow UI: http://localhost:8080 (user: `airflow`, pass: `password`).
- Run dbt locally (optional):
  ```bash
  source env/bin/activate
  cd custom_postgres
  dbt run
  dbt test
  ```
- Build/run standalone ETL image (optional):
  ```bash
  docker build -t custom-etl:latest etl
  docker run --rm --network custom_etl_project_etl_network custom-etl
  ```

## Conventions & Pitfalls
- Inside containers, connect to Postgres on hostnames `source_postgres` / `destination_postgres` and port `5432` (container-internal), not the published host ports (`5433`/`5434`).
- Airflow `DockerOperator` must use the compose network name `custom_etl_project_etl_network` to see the services.
- dbt config: The operator mounts the project at `/opt/dbt` and uses `--profiles-dir /root`; ensure host `~/.dbt/profiles.yml` has a `custom_postgres` profile that matches container connectivity.
- Avoid editing compiled outputs in `custom_postgres/target/**`; change sources in `models/**` and macros in `macros/**`.
- Credentials and secrets in compose are for local dev only; prefer env injection or secret stores for non-dev.
- When asking an agent to run `dbt`, specify whether to use the Airflow task (via DAG run) or local `dbt` (venv) to avoid ambiguity.

## Key Files
- Compose: [docker-compose.yaml](../docker-compose.yaml)
- Airflow DAG: [airflow/dags/etl_dag.py](../airflow/dags/etl_dag.py)
- Airflow image: [Dockerfile](../Dockerfile)
- ETL container: [etl/Dockerfile](../etl/Dockerfile), [etl/etl_script.py](../etl/etl_script.py)
- dbt project: [custom_postgres/dbt_project.yml](../custom_postgres/dbt_project.yml)
- dbt README: [custom_postgres/README.md](../custom_postgres/README.md)

## Agent Guidance
- Prefer minimal, surgical changes; do not modify generated dbt artifacts.
- For heavy operations, prefer Docker/DAG execution over long-running local processes unless explicitly requested.
- Before running commands, verify required services are up (Airflow, Postgres containers). If not, include `docker compose up -d ...` in the plan.
- If the compose project name changes, also update Airflow operator network references accordingly.

## Examples
- "Start the stack and trigger the `etl_and_dbt` DAG in Airflow, then show dbt run results."
- "Add a new dbt model that aggregates film ratings, with tests; wire it into the existing project."
- "Extend `etl/etl_script.py` to filter specific schemas; add a basic unit test harness."
- "Switch the dbt run to incremental materializations and update the model configs accordingly."

## References
- dbt quickstart and concepts: see [custom_postgres/README.md](../custom_postgres/README.md)
- Airflow `DockerOperator`: https://airflow.apache.org/docs/apache-airflow-providers-docker/stable/operators.html
- dbt-postgres image: https://github.com/dbt-labs/dbt-core/pkgs/container/dbt-postgres