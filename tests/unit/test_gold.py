"""Testes de contrato e definição das consultas Gold."""

from datetime import date

from src.pipelines.gold import event_bounds, expected_schema, view_queries

CONTRACT = {
    "fields": [{"name": "passenger_count", "type": "integer"}],
    "source": {"period": {"start_month": "2023-01", "end_month": "2023-05"}},
}


def test_event_bounds():
    assert event_bounds(CONTRACT) == (date(2023, 1, 1), date(2023, 6, 1))


def test_fact_schema():
    schema = expected_schema(CONTRACT)
    assert schema["passenger_count"] == "int"
    assert schema["_is_revenue_eligible"] == "boolean"
    assert "_raw_values" not in schema


def test_view_definitions():
    queries = view_queries("test.gold.fact", CONTRACT)
    assert set(queries) == {"vw_monthly_revenue", "vw_hourly_passengers"}
    assert "_is_revenue_eligible" in queries["vw_monthly_revenue"]
    assert "_is_passenger_eligible" in queries["vw_hourly_passengers"]
    assert "sequence(0, 23)" in queries["vw_hourly_passengers"]
