"""Valida a EDA com dados sintéticos e sessão compartilhada."""

from decimal import Decimal

import pytest

from src.analytics.exploratory import (
    descriptive,
    event_scope,
    grouped_metrics,
    measures,
    outlier_summary,
    quality_summary,
)

pytestmark = pytest.mark.integration


def test_exploratory_metrics(spark):
    """Preserva valores negativos elegíveis e exclui medidas inelegíveis."""
    fact = spark.sql("""
        SELECT * FROM VALUES
          (DATE '2023-05-01', 10.00, 2, true, true, 1.0D, 60L),
          (DATE '2023-05-01', -2.00, 0, true, true, 2.0D, 120L),
          (DATE '2023-05-01', 100.00, -1, false, false, -1.0D, 180L),
          (DATE '2023-06-01', 99.00, 1, true, true, 1.0D, 60L)
        AS t(pickup_date, total_amount, passenger_count, _is_revenue_eligible,
             _is_passenger_eligible, trip_distance, trip_duration_seconds)
    """)
    contract = {"source": {"period": {"start_month": "2023-05", "end_month": "2023-05"}}}
    df = measures(event_scope(fact, contract))
    row = grouped_metrics(df, "pickup_date").first()
    assert row.trips == 3
    assert row.revenue_eligible_trips == 2
    assert row.total_amount == Decimal("8.00")
    assert row.avg_passengers == 1
    stats = descriptive(df).first()
    assert stats.distance_count == 2
    assert stats.amount_count == 2
    assert outlier_summary(df, stats).first().amount_outliers == 0


def test_quality_reconciliation(spark):
    """Reconcilia inclusive competências sem registros rejeitados."""
    bronze = spark.sql("SELECT DATE '2023-05-01' AS _source_month FROM range(2)")
    fact = spark.sql("SELECT DATE '2023-05-01' AS _source_month, 'VALID' AS _quality_status")
    quarantine = bronze.limit(1)
    row = quality_summary(bronze, fact, quarantine).first()
    assert row.difference == 0
    assert row.rejection_rate == 0.5
    assert quality_summary(fact, fact, quarantine.limit(0)).first().rejected_records == 0
