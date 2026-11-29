"""Integration tests for the Spark execution environment."""

import sys

import pytest

pytestmark = pytest.mark.integration


def test_spark_version(spark):
    assert spark.version == "3.5.3"


def test_jvm_execution(spark):
    assert spark.range(10).count() == 10


def test_python_worker(spark):
    result = spark.sparkContext.parallelize([1, 2, 3, 4, 5]).map(lambda value: value * 2).collect()

    assert result == [2, 4, 6, 8, 10]


def test_python_worker_executable(spark):
    import os

    executable = (
        spark.sparkContext.parallelize([1], 1)
        .map(lambda _: __import__("sys").executable)
        .collect()[0]
    )

    assert os.path.normcase(os.path.abspath(executable)) == os.path.normcase(
        os.path.abspath(sys.executable)
    )


def test_dataframe_creation(sample_trips):
    assert sample_trips.count() == 5

    assert sample_trips.columns == [
        "trip_id",
        "VendorID",
        "passenger_count",
        "total_amount",
    ]


def test_spark_sql(spark):
    result = spark.sql("SELECT 10 + 20 AS result").first()

    assert result["result"] == 30


def test_parquet_roundtrip(spark, sample_trips, tmp_path):
    path = (tmp_path / "parquet").as_uri()

    sample_trips.write.mode("overwrite").parquet(path)

    result = spark.read.parquet(path)

    assert result.orderBy("trip_id").collect() == (sample_trips.orderBy("trip_id").collect())
