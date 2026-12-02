# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC ## Gold: per-city weather summary
# MAGIC Aggregates the Silver table into a Gold table of per-city stats over
# MAGIC the loaded window (avg/min/max temperature, total precipitation).

# COMMAND ----------
import os
import sys
from pyspark.sql.functions import avg, min as spark_min, max as spark_max, sum as spark_sum, round as spark_round

sys.path.append(os.path.dirname(__file__))
from _spark_session import get_spark, BASE_DIR  # noqa: E402

spark = get_spark()

# COMMAND ----------
silver_table_path = os.path.join(BASE_DIR, "silver_delta")
gold_table_path = os.path.join(BASE_DIR, "gold_delta")

silver_df = spark.read.format("delta").load(silver_table_path)

# COMMAND ----------
gold_df = (
    silver_df.groupBy("city")
    .agg(
        spark_round(avg("temp_max_c"), 1).alias("avg_temp_max_c"),
        spark_round(avg("temp_min_c"), 1).alias("avg_temp_min_c"),
        spark_round(spark_max("temp_max_c"), 1).alias("highest_temp_c"),
        spark_round(spark_min("temp_min_c"), 1).alias("lowest_temp_c"),
        spark_round(spark_sum("precipitation_mm"), 1).alias("total_precipitation_mm"),
    )
    .orderBy("city")
)

(
    gold_df.write.format("delta")
    .mode("overwrite")
    .save(gold_table_path)
)

print(f"Wrote gold Delta table to {gold_table_path}")
gold_df.show(truncate=False)
