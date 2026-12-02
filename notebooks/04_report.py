# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC ## Report: quick summary queries over the Gold table
# MAGIC On Databricks, `gold_delta` can also be registered as a table and
# MAGIC queried from Databricks SQL / a dashboard.

# COMMAND ----------
import os
import sys

sys.path.append(os.path.dirname(__file__))
from _spark_session import get_spark, BASE_DIR  # noqa: E402

spark = get_spark()

# COMMAND ----------
gold_table_path = os.path.join(BASE_DIR, "gold_delta")
gold_df = spark.read.format("delta").load(gold_table_path)
gold_df.createOrReplaceTempView("gold_weather")

# COMMAND ----------
print("Warmest city (avg max temp):")
spark.sql(
    "SELECT city, avg_temp_max_c FROM gold_weather ORDER BY avg_temp_max_c DESC LIMIT 1"
).show()

# COMMAND ----------
print("Coldest city (avg min temp):")
spark.sql(
    "SELECT city, avg_temp_min_c FROM gold_weather ORDER BY avg_temp_min_c ASC LIMIT 1"
).show()

# COMMAND ----------
print("Wettest city (total precipitation):")
spark.sql(
    "SELECT city, total_precipitation_mm FROM gold_weather ORDER BY total_precipitation_mm DESC LIMIT 1"
).show()

# COMMAND ----------
print("Full summary:")
gold_df.orderBy("city").show(truncate=False)
