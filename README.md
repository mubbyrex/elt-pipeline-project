# Custom ETL Pipeline Project

A comprehensive, production-inspired **Extract-Transform-Load (ETL)** pipeline project built with modern data engineering tools. This project demonstrates end-to-end data integration, orchestration, and transformation workflows.

## Project Overview

I built this project to really understand how modern data pipelines work in the real world. Instead of learning each tool in isolation, I wanted to see how Apache Airflow, dbt, PostgreSQL, and Docker work together to create a complete data engineering solution. The project simulates a realistic scenario where you extract data from one database, transform it intelligently, and load it into another—all orchestrated and monitored automatically.

## Architecture

```
Source PostgreSQL DB → ETL Script → Destination PostgreSQL DB
                            ↓
                    dbt Transformations
                            ↓
                    Airflow Orchestration
```

## Technologies & Components

**Apache Airflow** - The Brain of the Operation
This is what orchestrates everything. I use Airflow to schedule workflows, monitor their execution, and handle all the scheduling logic. It's got this really nice web UI where I can see what's running, what failed, and what comes next. The webserver runs on localhost:8080, and there's a scheduler constantly checking if tasks need to run.

**PostgreSQL Databases** - Where the Data Lives
I'm using three separate databases:

- Source database (Port 5433) - Contains the raw film data I'm working with
- Destination database (Port 5434) - Where transformed data ends up
- Airflow database - Stores all the metadata about workflow runs and history

**dbt** - The Transformation Engine
This is where the magic happens. I write SQL models that transform raw data into something useful. It's in the `./custom_postgres/` directory, and I love how dbt lets me organize transformations as code with testing and documentation built in. Macros make recurring logic reusable, and tests catch data quality issues automatically.

**ETL Script** - The Data Mover
A custom Python script at `./etl/etl_script.py` that handles the initial extract and load. It bridges the gap between source and destination databases, and I can customize it as needed.

**Airbyte** - The Swiss Army Knife
Configured in the project (and optional) for more flexible data integration scenarios. It's there if I want to connect additional data sources in the future.

## Project Structure

Here's how I organized everything:

```
custom_etl_project/
├── docker-compose.yaml          # Brings everything up together
├── Dockerfile                    # Custom Airflow image with dependencies
├── airflow/
│   ├── airflow.cfg             # Airflow settings
│   └── dags/
│       └── etl_dag.py          # Where I define the workflow
├── custom_postgres/            # The dbt project
│   ├── dbt_project.yml         # dbt configuration
│   ├── models/
│   │   └── example/
│   │       ├── actors.sql
│   │       ├── films.sql
│   │       ├── film_actors.sql
│   │       ├── film_ratings.sql
│   │       └── film_classification.sql
│   ├── macros/                 # Reusable transformation snippets
│   │   └── film_ratings_macro.sql
│   ├── tests/                  # Tests to verify data quality
│   └── target/                 # Compiled SQL (don't edit this)
├── etl/
│   ├── Dockerfile
│   └── etl_script.py           # Python script for extract and load
├── source_db_init/
│   └── init.sql                # Initial sample data (film data)
└── env/                        # Python virtual environment
```

## Getting Started

**What You'll Need**

- Docker and Docker Compose installed (this is the only real requirement)
- Python 3.12+ if you want to mess with dbt locally
- Git

**Starting Everything Up**

Simply run:

```bash
docker-compose up -d
```

This spins up all the services in the background. Give it a moment to initialize.

**Check Out the Airflow Dashboard**
Once everything is running, head to:

- URL: `http://localhost:8080`
- Username: `airflow`
- Password: `password`

This is where you can see your workflows in action. Click on a DAG to see its tasks, check logs, and manually trigger runs.

**Connect to the Databases**

If you want to query the databases directly:

Source Database:

```
Host: localhost
Port: 5433
User: postgres
Password: secret
Database: source_db
```

Destination Database:

```
Host: localhost
Port: 5434
User: postgres
Password: secret
Database: destination_db
```

Use any SQL client (DBeaver, pgAdmin, or psql) to connect and explore the data.

**Shut It All Down**

When you're done:

```bash
docker-compose down
```

## What I Built & Learned

**The Data Models**

I created several dbt models to work with film data:

- **actors.sql** - Extracts and cleans actor information
- **films.sql** - Creates a clean film dimension table
- **film_actors.sql** - Links films and actors together (many-to-many)
- **film_ratings.sql** - Calculates analytics-friendly ratings using a reusable macro
- **film_classification.sql** - Organizes film classifications


## How It Actually Works

The pipeline flows like this:

1. **Extract** - Data comes in from the source database
2. **Transform** - dbt models apply business logic and clean the data
3. **Load** - Results get written to the destination database
4. **Orchestrate** - Airflow manages when everything runs and handles failures
5. **Monitor** - I can watch it all happen in the Airflow dashboard

It's a cycle that repeats, and Airflow makes sure each step happens in the right order, every time.

## Configuration

**Environment Variables** (in docker-compose.yaml)

The compose file sets up credentials and keys for all the services. In production, these would come from a secret management system, but for a learning project, they're right in the config.

**dbt Profiles**

The dbt setup uses a profile called `custom_postgres` with a `dev` target. This tells dbt which database to connect to and where to put the transformed data.

## Sample Data

The project starts with a Sakila film database (a common sample dataset in the SQL community). It has:

- Films with metadata and ratings
- Actors and their filmography
- Classification information
- Rental and payment data

This gives me a realistic dataset to practice with without needing to create fake data from scratch.



## Learning Resources

If you're looking to understand these technologies deeper:

- Apache Airflow docs (https://airflow.apache.org/) - Honestly, the best resource
- dbt docs (https://docs.getdbt.com/) - Great interactive tutorials
- PostgreSQL docs (https://www.postgresql.org/docs/) - The reference
- Docker docs (https://docs.docker.com/) - For containerization concepts


## Final Thoughts



Built for learning. Feel free to fork, modify, and learn from it too.
