# Use the official Airflow image as the base
FROM apache/airflow:2.8.4

USER root

RUN apt-get update && \
    apt-get install -y wget gnupg && \
    echo "deb http://apt.postgresql.org/pub/repos/apt bookworm-pgdg main" > /etc/apt/sources.list.d/pgdg.list && \
    wget -qO - https://www.postgresql.org/media/keys/ACCC4CF8.asc | apt-key add - && \
    apt-get update && \
    apt-get install -y postgresql-client-18

# 🔥 Switch back
USER airflow

# Install the Docker provider for Airflow
RUN pip install apache-airflow-providers-docker