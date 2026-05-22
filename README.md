Crypto ETL Pipeline with Apache Airflow

A simple end-to-end ETL pipeline project built using Apache Airflow, PostgreSQL, and Docker via Astronomer Astro CLI.

This project demonstrates how to:

Extract cryptocurrency data
Transform and clean data
Load data into PostgreSQL staging table
Perform final upsert into production table
Orchestrate workflows using Airflow DAGs
Project Architecture
            +------------------+
            | Crypto API/Data |
            +--------+---------+
                     |
                     v
            +------------------+
            | Extract Process  |
            +--------+---------+
                     |
                     v
            +------------------+
            | Transform Data   |
            +--------+---------+
                     |
                     v
            +------------------+
            | PostgreSQL       |
            | Staging Table    |
            +--------+---------+
                     |
                     v
            +------------------+
            | Final Upsert     |
            | Production Table |
            +------------------+
Technologies Used
Apache Airflow
PostgreSQL
Python
Docker
Astronomer Astro CLI
Pandas
SQLAlchemy
DAG Workflow
extract_data
      ↓
transform_data
      ↓
load_staging
      ↓
load_data
Project Structure
project/
│
├── dags/
│   └── crypto_pipeline.py
│
├── include/
│   ├── extract/
│   │   └── crypto_extract.py
│   │
│   ├── transform/
│   │   └── crypto_transform.py
│   │
│   ├── load/
│   │   ├── crypto_load_staging.py
│   │   └── crypto_load_final.py
│
├── requirements.txt
├── Dockerfile
└── README.md