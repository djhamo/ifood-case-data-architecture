"""Valida indicadores com dados sintéticos gerados na JVM."""

from decimal import Decimal

import pytest

from src.pipelines.gold import view_queries

pytestmark = pytest.mark.integration


def test_analytics(monkeypatch):
    import sys

    from pyspark.sql import SparkSession

    monkeypatch.setenv("PYSPARK_PYTHON", sys.executable)
    monkeypatch.setenv("PYSPARK_DRIVER_PYTHON", sys.executable)
    spark = (
        SparkSession.builder.master("local[1]")
        .appName("Gold Analytics Tests")
        .config("spark.ui.enabled", "false")
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .config("spark.sql.shuffle.partitions", "1")
        .getOrCreate()
    )
    try:
        spark.sql("""
            SELECT * FROM VALUES
                (DATE '2023-05-01', 8, 10.00, 2, true, true),
                (DATE '2023-05-01', 8, -2.00, 0, true, true),
                (DATE '2023-05-01', 8, 100.00, 4, false, true),
                (DATE '2023-05-01', 8, 12.00, -1, true, false)
            AS t(reference_month, pickup_hour, total_amount, passenger_count,
                _is_revenue_eligible, _is_passenger_eligible)
        """).createOrReplaceTempView("gold_test_fact")
        contract = {"source": {"period": {"start_month": "2023-05", "end_month": "2023-05"}}}
        queries = view_queries("gold_test_fact", contract)
        monthly = spark.sql(queries["vw_monthly_revenue"]).first()
        assert monthly.total_amount == Decimal("20.00")
        assert monthly.eligible_trips == 3
        hourly = spark.sql(queries["vw_hourly_passengers"])
        assert hourly.count() == 24
        row = hourly.where("pickup_hour = 8").first()
        assert row.passengers == 6
        assert row.avg_passengers_per_trip == 2
        assert row.avg_daily_passengers == pytest.approx(6 / 31)
        assert hourly.where("pickup_hour = 9").first().passengers == 0
    finally:
        spark.stop()
