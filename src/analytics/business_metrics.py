"""Indicadores de negócio sobre o modelo analítico Gold."""

from datetime import date

from src.pipelines.gold import event_bounds


def financial_summary(monthly):
    """Calcula média mensal da frota e média ponderada por viagem."""
    from pyspark.sql import functions as F

    return monthly.agg(
        F.count("*").alias("months"),
        F.count("total_amount").alias("months_with_amount"),
        F.sum("trips").alias("trips"),
        F.sum("eligible_trips").alias("eligible_trips"),
        F.sum("total_amount").alias("total_amount"),
        F.avg("total_amount").alias("avg_monthly_amount"),
    ).withColumn(
        "avg_trip_amount",
        F.expr("total_amount / nullif(eligible_trips, 0)"),
    )


def validate_results(monthly, hourly, contract, target_month):
    """Bloqueia publicação com calendário ou denominadores inconsistentes."""
    start, end = event_bounds(contract)
    expected = []
    month = start
    while month < end:
        expected.append(month)
        month = date(month.year + (month.month == 12), month.month % 12 + 1, 1)
    rows = monthly.limit(len(expected) + 1).collect()
    if sorted(r.reference_month for r in rows) != expected:
        raise ValueError("Calendário mensal divergente.")
    if any(
        r.eligible_trips <= 0 or r.eligible_trips > r.trips or r.total_amount is None for r in rows
    ):
        raise ValueError("Mês sem cobertura financeira ou denominador inválido.")
    hours = hourly.limit(25).collect()
    if sorted(r.pickup_hour for r in hours) != list(range(24)):
        raise ValueError("Calendário horário divergente.")
    from calendar import monthrange

    days = monthrange(target_month.year, target_month.month)[1]
    if any(
        r.reference_month != target_month
        or r.calendar_days != days
        or not 0 <= r.eligible_trips <= r.trips
        for r in hours
    ):
        raise ValueError("Competência ou denominador horário inválido.")
    target = next((r for r in rows if r.reference_month == target_month), None)
    if target is None or sum(r.trips for r in hours) != target.trips:
        raise ValueError("Volume horário não reconciliado com o mês.")
