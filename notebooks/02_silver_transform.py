# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC ## Silver: clean and flatten the bronze weather data
# MAGIC Explodes the per-day arrays returned by Open-Meteo into one row per
# MAGIC city/day, casts types, and writes a cleaned Silver Delta table.

# COMMAND ----------
import os
import sys
from pyspark.sql.functions import col, explode, arrays_zip

sys.path.append(os.path.dirname(__file__))
from _spark_session import get_spark, BASE_DIR  # noqa: E402

spark = get_spark()

# COMMAND ----------
bronze_table_path = os.path.join(BASE_DIR, "bronze_delta")
silver_table_path = os.path.join(BASE_DIR, "silver_delta")

bronze_df = spark.read.format("delta").load(bronze_table_path)

# COMMAND ----------
zipped = bronze_df.withColumn(
    "daily_zipped",
    arrays_zip(
        col("daily.time"),
        col("daily.temperature_2m_max"),
        col("daily.temperature_2m_min"),
        col("daily.precipitation_sum"),
    ),
)

exploded = zipped.withColumn("day", explode(col("daily_zipped")))

silver_df = exploded.select(
    col("city"),
    col("day.time").cast("date").alias("date"),
    col("day.temperature_2m_max").cast("double").alias("temp_max_c"),
    col("day.temperature_2m_min").cast("double").alias("temp_min_c"),
    col("day.precipitation_sum").cast("double").alias("precipitation_mm"),
    col("ingested_at"),
).dropna(subset=["date"])

(
    silver_df.write.format("delta")
    .mode("overwrite")
    .save(silver_table_path)
)

print(f"Wrote silver Delta table to {silver_table_path}")
silver_df.orderBy("city", "date").show(10, truncate=False)
