# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC ## Bronze: ingest raw weather JSON into a Delta table
# MAGIC Reads the latest raw JSON file produced by `scripts/extract.py` and writes
# MAGIC it unchanged (plus an ingestion timestamp) into a Bronze Delta table.

# COMMAND ----------
import glob
import os
import sys
from pyspark.sql.functions import current_timestamp, explode, col

sys.path.append(os.path.dirname(__file__))
from _spark_session import get_spark, BASE_DIR  # noqa: E402

spark = get_spark()

# COMMAND ----------
bronze_input_dir = os.path.join(BASE_DIR, "bronze")
bronze_table_path = os.path.join(BASE_DIR, "bronze_delta")

latest_file = max(glob.glob(os.path.join(bronze_input_dir, "weather_*.json")))
print(f"Reading {latest_file}")

raw_df = spark.read.option("multiline", "true").json(latest_file)

# COMMAND ----------
bronze_df = raw_df.withColumn("ingested_at", current_timestamp())

(
    bronze_df.write.format("delta")
    .mode("overwrite")
    .save(bronze_table_path)
)

print(f"Wrote bronze Delta table to {bronze_table_path}")
bronze_df.show(5, truncate=False)
