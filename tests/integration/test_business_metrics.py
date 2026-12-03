"""Valida indicadores com dados sintéticos e sessão Spark compartilhada."""

from datetime import date
from decimal import Decimal

import pytest

from src.analytics.business_metrics import financial_summary, validate_results
from src.pipelines.gold import view_queries

pytestmark = pytest.mark.integration


def test_business_metrics(spark):
    """Valida média mensal, ponderação, zeros, negativos e calendário."""
    contract = {"source": {"period": {"start_month": "2023-04", "end_month": "2023-05"}}}
    spark.sql("""
        SELECT * FROM VALUES
            (DATE '2023-04-01', 8, 30.00, 1, true, true),
            (DATE '2023-05-01', 8, 10.00, 2, true, true),
            (DATE '2023-05-01', 8, -4.00, 0, true, true),
            (DATE '2023-05-01', 8, 100.00, -1, false, false)
        AS t(reference_month, pickup_hour, total_amount, passenger_count,
             _is_revenue_eligible, _is_passenger_eligible)
    """).createOrReplaceTempView("business_test_fact")
    try:
        queries = view_queries("business_test_fact", contract)
        monthly = spark.sql(queries["vw_monthly_revenue"])
        hourly = spark.sql(queries["vw_hourly_passengers"]).where(
            "reference_month = DATE '2023-05-01'"
        )
        validate_results(monthly, hourly, contract, date(2023, 5, 1))
        result = financial_summary(monthly).first()
        assert result.total_amount == Decimal("36.00")
        assert result.avg_monthly_amount == Decimal("18.00")
        assert result.avg_trip_amount == Decimal("12.00")
        peak = hourly.where("pickup_hour = 8").first()
        assert peak.avg_passengers_per_trip == 1
        assert peak.avg_daily_passengers == pytest.approx(2 / 31)
        assert hourly.where("pickup_hour = 9").first().avg_passengers_per_trip is None
        with pytest.raises(ValueError, match="Calendário horário"):
            validate_results(monthly, hourly.where("pickup_hour != 9"), contract, date(2023, 5, 1))
    finally:
        spark.catalog.dropTempView("business_test_fact")
