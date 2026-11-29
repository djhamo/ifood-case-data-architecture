"""Integration tests for Delta Lake capabilities."""

import pytest
from delta.tables import DeltaTable
from pyspark.sql import functions as F

pytestmark = pytest.mark.integration


@pytest.fixture
def delta_table(spark, sample_trips, delta_path):
    """Create an isolated Delta table for each test."""

    (sample_trips.write.format("delta").mode("overwrite").save(delta_path))

    return DeltaTable.forPath(spark, delta_path)


def test_delta_write_read(delta_table):
    assert delta_table.toDF().count() == 5


def test_delta_format(spark, delta_table, delta_path):
    assert DeltaTable.isDeltaTable(spark, delta_path)


def test_delta_data_integrity(delta_table):
    result = delta_table.toDF().agg(F.sum("total_amount").alias("total")).first()

    assert result["total"] == pytest.approx(131.00)


def test_delta_append(spark, delta_table, delta_path):
    new_data = spark.createDataFrame(
        [(6, 2, 2, 35.00)],
        schema=delta_table.toDF().schema,
    )

    (new_data.write.format("delta").mode("append").save(delta_path))

    assert delta_table.toDF().count() == 6


def test_delta_merge(spark, delta_table):
    updates = spark.createDataFrame(
        [
            (3, 1, 3, 45.00),
            (6, 2, 2, 35.00),
        ],
        schema=delta_table.toDF().schema,
    )

    (
        delta_table.alias("target")
        .merge(
            updates.alias("source"),
            "target.trip_id = source.trip_id",
        )
        .whenMatchedUpdateAll()
        .whenNotMatchedInsertAll()
        .execute()
    )

    result = delta_table.toDF()

    assert result.count() == 6

    updated = result.filter(F.col("trip_id") == 3).first()

    assert updated["total_amount"] == 45.00


def test_delta_idempotency(spark, delta_table):
    updates = spark.createDataFrame(
        [(6, 2, 2, 35.00)],
        schema=delta_table.toDF().schema,
    )

    def execute_merge():
        (
            delta_table.alias("target")
            .merge(
                updates.alias("source"),
                "target.trip_id = source.trip_id",
            )
            .whenMatchedUpdateAll()
            .whenNotMatchedInsertAll()
            .execute()
        )

    execute_merge()

    first_result = delta_table.toDF().orderBy("trip_id").collect()

    execute_merge()

    second_result = delta_table.toDF().orderBy("trip_id").collect()

    assert first_result == second_result
    assert len(second_result) == 6


def test_delta_time_travel(
    spark,
    delta_table,
    delta_path,
):
    delta_table.delete("trip_id = 1")

    assert delta_table.toDF().count() == 4

    original = spark.read.format("delta").option("versionAsOf", 0).load(delta_path)

    assert original.count() == 5


def test_delta_history(delta_table):
    delta_table.delete("trip_id = 1")

    history = delta_table.history()

    operations = {row["operation"] for row in history.select("operation").collect()}

    assert "WRITE" in operations
    assert "DELETE" in operations
    assert history.count() >= 2
