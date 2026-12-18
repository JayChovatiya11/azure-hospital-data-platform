# Azure Hospital Data Platform

End-to-end Azure data engineering project by Jay Chovatiya implementing Medallion Architecture for hospital operations analytics.

## Architecture
SQL Server / CSV sources -> Azure Data Factory incremental ingestion -> ADLS Gen2 Bronze -> Azure Databricks PySpark validation and Silver Delta tables -> Gold dimensional model with SCD Type 2 -> Power BI-ready views.

## Stack
Azure Data Factory, ADLS Gen2, Azure Databricks, PySpark, Delta Lake, Azure Key Vault, SQL, Python.

## Features
- Watermark-based incremental loading with audit table
- Schema, null, duplicate and referential-integrity checks
- Bronze/Silver/Gold medallion layers
- SCD Type 2 patient/department dimensions, fact_encounters
- Idempotent Delta MERGE, replay-safe partitions
- Cost-aware cluster and partitioning notes

## Layout
- `src/` PySpark bronze-to-silver and silver-to-gold jobs
- `adf/` pipeline definition template
- `sql/` gold views and audit DDL
- `sample_data/` synthetic hospital sample rows (no real patient data)
- `docs/` design decisions and interview walkthrough
