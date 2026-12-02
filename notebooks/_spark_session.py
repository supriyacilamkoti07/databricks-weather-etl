"""Shared helper: build a local SparkSession with Delta Lake enabled.

On Databricks this is unnecessary (a `spark` session already exists), so each
notebook calls `get_spark()` which returns the existing `spark` if present,
otherwise builds a local one.
"""
import os

BASE_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def get_spark():
    try:
        return spark  # noqa: F821 - provided by the Databricks runtime
    except NameError:
        from delta import configure_spark_with_delta_pip
        from pyspark.sql import SparkSession

        builder = (
            SparkSession.builder.appName("weather-etl")
            .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
            .config(
                "spark.sql.catalog.spark_catalog",
                "org.apache.spark.sql.delta.catalog.DeltaCatalog",
            )
        )
        return configure_spark_with_delta_pip(builder).getOrCreate()
