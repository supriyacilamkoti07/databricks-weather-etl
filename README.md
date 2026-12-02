# Databricks Weather ETL

A small end-to-end data engineering project using **PySpark + Delta Lake** in a **medallion architecture (Bronze → Silver → Gold)**. Built to run two ways:

1. **Locally** with open-source PySpark + Delta Lake (no Databricks account needed) — good for testing/CI.
2. **On Databricks** (Community Edition is free) by importing the notebooks in `notebooks/` — good for a portfolio demo with real Databricks Workflows/Jobs and Databricks SQL.

## Pipeline

```
Open-Meteo API ──► Bronze (raw JSON/CSV) ──► Silver (cleaned, typed Delta table) ──► Gold (daily city aggregates)
```

- **Extract**: `scripts/extract.py` pulls daily weather for a handful of cities from the free [Open-Meteo API](https://open-meteo.com/) (no API key required).
- **Bronze**: raw API response saved as-is (JSON/CSV) to `data/bronze/`.
- **Silver**: `notebooks/02_silver_transform.py` cleans/types the data and writes a Delta table.
- **Gold**: `notebooks/03_gold_aggregate.py` computes daily min/max/avg temperature per city into a Delta table.
- **Query**: `notebooks/04_report.py` runs a few summary queries over the Gold table.

## Project structure

```
databricks-weather-etl/
├── README.md
├── requirements.txt
├── scripts/
│   └── extract.py          # Extract: calls Open-Meteo API → writes bronze data
├── notebooks/
│   ├── 01_bronze_ingest.py  # Databricks-notebook-formatted: load raw data into a Delta bronze table
│   ├── 02_silver_transform.py
│   ├── 03_gold_aggregate.py
│   └── 04_report.py
└── data/
    ├── bronze/
    ├── silver/
    └── gold/
```

## Run locally

```bash
pip install -r requirements.txt
python scripts/extract.py
python notebooks/01_bronze_ingest.py
python notebooks/02_silver_transform.py
python notebooks/03_gold_aggregate.py
python notebooks/04_report.py
```

## Run on Databricks

1. Create a free [Databricks Community Edition](https://community.cloud.databricks.com/) account.
2. In the workspace, **Import** each file under `notebooks/` (File → Import → from file). They're plain `.py` files with `# COMMAND ----------` cell markers, so Databricks recognizes them as notebooks automatically.
3. Attach them to a cluster and run in order (01 → 04), or chain them into a **Databricks Workflow (Job)** to schedule the pipeline daily.
4. Optionally point the Gold table at **Databricks SQL** to build a small dashboard.

## Why this project

Built as a portfolio piece to demonstrate core data engineering skills relevant to the Canadian job market: cloud-oriented pipeline design, Delta Lake / medallion architecture, and basic orchestration — skills frequently requested in Canadian data engineer postings (cloud platforms, structured ETL, reporting).
