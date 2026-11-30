"""Valida indicadores com dados sintéticos gerados na JVM."""

from decimal import Decimal

import pytest

from src.pipelines.gold import view_queries

pytestmark = pytest.mark.integration


def test_analytics(spark):
    """Valida as agregações financeiras e de passageiros da Gold."""

    try:
        spark.sql("""
            SELECT * FROM VALUES
                (DATE '2023-05-01', 8, 10.00, 2, true, true),
                (DATE '2023-05-01', 8, -2.00, 0, true, true),
                (DATE '2023-05-01', 8, 100.00, 4, false, true),
                (DATE '2023-05-01', 8, 12.00, -1, true, false)
            AS t(
                reference_month,
                pickup_hour,
                total_amount,
                passenger_count,
                _is_revenue_eligible,
                _is_passenger_eligible
            )
        """).createOrReplaceTempView("gold_test_fact")

        contract = {
            "source": {
                "period": {
                    "start_month": "2023-05",
                    "end_month": "2023-05",
                }
            }
        }

        queries = view_queries("gold_test_fact", contract)

        # Valida os indicadores financeiros.
        monthly = spark.sql(queries["vw_monthly_revenue"]).first()

        assert monthly.total_amount == Decimal("20.00")
        assert monthly.eligible_trips == 3

        # Valida os indicadores de passageiros.
        hourly = spark.sql(queries["vw_hourly_passengers"])

        assert hourly.count() == 24

        row = hourly.where("pickup_hour = 8").first()

        assert row.passengers == 6
        assert row.avg_passengers_per_trip == 2
        assert row.avg_daily_passengers == pytest.approx(6 / 31)

        # Valida uma faixa horária sem viagens.
        empty_hour = hourly.where("pickup_hour = 9").first()

        assert empty_hour.passengers == 0

    finally:
        # Remove apenas o recurso criado pelo teste.
        spark.catalog.dropTempView("gold_test_fact")
