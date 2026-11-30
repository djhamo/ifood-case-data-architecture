"""Publicação analítica por competência, com escritor único."""

from datetime import date, timedelta
from uuid import uuid4

from src.monitoring.ingestion_manifest import DATASET, table_name
from src.monitoring.pipeline_runs import finish_run, start_run
from src.pipelines.bronze import validate_selection
from src.pipelines.silver import replace_month

METADATA = {
    "_source_file": "string",
    "_source_month": "date",
    "_source_checksum": "string",
    "_batch_id": "string",
    "_record_hash": "string",
    "_schema_version": "string",
    "_ingested_at": "timestamp",
    "pickup_date": "date",
    "pickup_hour": "int",
    "reference_month": "date",
    "trip_duration_seconds": "bigint",
    "_quality_status": "string",
    "_quality_flags": "array<string>",
    "_is_revenue_eligible": "boolean",
    "_is_passenger_eligible": "boolean",
    "_processed_at": "timestamp",
    "_validation_run_id": "string",
}


def expected_schema(contract):
    """Define a projeção analítica sem o JSON redundante de origem."""
    fields = {f["name"]: "int" if f["type"] == "integer" else f["type"] for f in contract["fields"]}
    return fields | METADATA


def event_bounds(contract):
    """Retorna intervalo semiaberto de competências analíticas."""
    period = contract["source"]["period"]
    start = date.fromisoformat(period["start_month"] + "-01")
    end = date.fromisoformat(period["end_month"] + "-01")
    return start, (end.replace(day=28) + timedelta(days=4)).replace(day=1)


def build_fact(df, contract, run_id):
    """Preserva a granularidade e os critérios de elegibilidade da Silver."""
    from pyspark.sql import functions as F

    expected = expected_schema(contract)
    actual = {f.name: f.dataType.simpleString() for f in df.schema}
    if any(actual.get(name) != kind for name, kind in expected.items()):
        raise ValueError("Schema Silver incompatível com o modelo Gold.")
    return (
        df.select(*expected)
        .withColumn("_gold_run_id", F.lit(run_id))
        .withColumn("_gold_processed_at", F.current_timestamp())
    )


def view_queries(fact, contract):
    """Gera consultas com denominadores explícitos e calendário completo."""
    start, end = event_bounds(contract)
    monthly = f"""
        WITH calendar AS (
            SELECT explode(sequence(DATE '{start}',
                add_months(DATE '{end}', -1), INTERVAL 1 MONTH)) AS reference_month
        ), totals AS (
            SELECT reference_month, count(*) AS trips,
                count_if(_is_revenue_eligible) AS eligible_trips,
                sum(CASE WHEN _is_revenue_eligible THEN total_amount END) AS total_amount,
                avg(CASE WHEN _is_revenue_eligible THEN total_amount END) AS avg_trip_amount
            FROM {fact}
            WHERE reference_month >= DATE '{start}' AND reference_month < DATE '{end}'
            GROUP BY reference_month
        )
        SELECT c.reference_month, coalesce(t.trips, 0) AS trips,
            coalesce(t.eligible_trips, 0) AS eligible_trips,
            t.total_amount, t.avg_trip_amount
        FROM calendar c LEFT JOIN totals t ON c.reference_month = t.reference_month
    """
    hourly = f"""
        WITH calendar AS (
            SELECT explode(sequence(DATE '{start}',
                add_months(DATE '{end}', -1), INTERVAL 1 MONTH)) AS reference_month
        ), hours AS (SELECT explode(sequence(0, 23)) AS pickup_hour), totals AS (
            SELECT reference_month, pickup_hour, count(*) AS trips,
                count_if(_is_passenger_eligible) AS eligible_trips,
                sum(CASE WHEN _is_passenger_eligible THEN passenger_count END) AS passengers,
                avg(CASE WHEN _is_passenger_eligible THEN passenger_count END)
                    AS avg_passengers_per_trip
            FROM {fact}
            WHERE reference_month >= DATE '{start}' AND reference_month < DATE '{end}'
            GROUP BY reference_month, pickup_hour
        )
        SELECT c.reference_month, h.pickup_hour, dayofmonth(last_day(c.reference_month))
                AS calendar_days,
            coalesce(t.trips, 0) AS trips, coalesce(t.eligible_trips, 0) AS eligible_trips,
            CASE WHEN t.trips IS NULL THEN 0 ELSE t.passengers END AS passengers,
            t.avg_passengers_per_trip,
            CASE WHEN t.trips IS NULL THEN 0 ELSE t.passengers END /
                dayofmonth(last_day(c.reference_month)) AS avg_daily_passengers
        FROM calendar c CROSS JOIN hours h LEFT JOIN totals t
            ON c.reference_month = t.reference_month AND h.pickup_hour = t.pickup_hour
    """
    return {"vw_monthly_revenue": monthly, "vw_hourly_passengers": hourly}


def validate_month(spark, accepted, rejected, runs, row):
    """Exige saídas Silver reconciliadas e tentativa concluída."""
    from pyspark.sql import functions as F

    good, bad = accepted.count(), rejected.count()
    if good + bad != row.record_count:
        raise ValueError("Silver e quarentena não reconciliadas com o Manifest.")
    ids = set()
    for df, statuses in ((accepted, ["VALID", "WARNING"]), (rejected, ["REJECTED"])):
        invalid = (
            ~F.col("_batch_id").eqNullSafe(row.ingestion_id)
            | ~F.col("_source_checksum").eqNullSafe(row.checksum_sha256)
            | ~F.col("_schema_version").eqNullSafe(row.contract_version)
            | ~F.coalesce(F.col("_quality_status").isin(*statuses), F.lit(False))
        )
        if df.where(invalid).limit(1).count():
            raise ValueError("Identidade ou classificação Silver divergente.")
        ids.update(r[0] for r in df.select("_validation_run_id").distinct().collect())
    if len(ids) != 1 or None in ids:
        raise ValueError("Execução Silver ausente ou inconsistente.")
    run_id = next(iter(ids))
    evidence = spark.table(runs).where(
        (F.col("run_id") == run_id)
        & (F.col("source_month") == row.source_month)
        & (F.col("batch_id") == row.ingestion_id)
        & (F.col("status") == "SUCCEEDED")
        & (F.col("records_read") == row.record_count)
        & (F.col("records_written") == good)
        & (F.col("records_rejected") == bad)
    )
    if evidence.count() != 1:
        raise ValueError("Evidência de sucesso Silver não encontrada.")
    return good


def ingest_gold(ctx):
    """Publica a fato e as views após validar todas as competências."""
    from pyspark.sql import functions as F

    if not ctx.is_databricks:
        raise RuntimeError("Execute a publicação no Databricks.")
    spark, contract = ctx.require_spark(), ctx.load_contract()
    catalog = ctx.catalog
    manifest = table_name(catalog)
    rows = (
        spark.table(manifest)
        .where((F.col("dataset") == DATASET) & F.col("is_selected"))
        .orderBy("source_month")
        .collect()
    )
    validate_selection(rows, contract, ctx.bucket)
    if any(row.status != "SUCCEEDED" for row in rows):
        raise ValueError("Bronze ainda não concluída.")
    silver = spark.table(f"{catalog}.silver.yellow_taxi_trips")
    quarantine = spark.table(f"{catalog}.silver.quarantined_trips")
    silver_runs = f"{catalog}.monitoring.pipeline_runs"
    runs = f"{catalog}.monitoring.gold_pipeline_runs"
    fact = f"{catalog}.gold.fact_yellow_taxi_trips"
    months = [row.source_month for row in rows]
    for df in (silver, quarantine):
        if df.where(~F.coalesce(F.col("_source_month").isin(*months), F.lit(False))).count():
            raise ValueError("Competência inesperada na Silver ou quarentena.")
    validated = []
    for row in rows:
        predicate = f"_source_month = DATE '{row.source_month.isoformat()}'"
        accepted = silver.where(predicate)
        good = validate_month(spark, accepted, quarantine.where(predicate), silver_runs, row)
        validated.append((row, predicate, good))
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.gold")
    if spark.catalog.tableExists(fact):
        unexpected = ~F.coalesce(F.col("_source_month").isin(*months), F.lit(False))
        if spark.table(fact).where(unexpected).count():
            raise ValueError("Competência inesperada na Gold; revisão manual necessária.")
    results = []
    for row, predicate, good in validated:
        month, run_id = row.source_month.isoformat(), uuid4().hex
        start_run(spark, runs, run_id, month, row.ingestion_id)
        try:
            source = silver.where(predicate)
            projected = build_fact(source, contract, run_id)
            replace_month(spark, projected, fact, predicate)
            persisted = spark.table(fact).where(predicate)
            if persisted.count() != good:
                raise RuntimeError("Contagem Gold divergente.")
            if persisted.where(~F.col("_gold_run_id").eqNullSafe(run_id)).count():
                raise RuntimeError("Identidade da execução Gold divergente.")
            columns = list(expected_schema(contract))
            left, right = source.select(*columns), persisted.select(*columns)
            if left.exceptAll(right).limit(1).count() or right.exceptAll(left).limit(1).count():
                raise RuntimeError("Conteúdo Gold divergente da Silver.")
            finish_run(spark, runs, run_id, "SUCCEEDED", (good, good, 0))
            results.append((month, run_id, good))
        except Exception:
            finish_run(spark, runs, run_id, "FAILED")
            raise
    for name, query in view_queries(fact, contract).items():
        spark.sql(f"CREATE OR REPLACE VIEW {catalog}.gold.{name} AS {query}")
    return results
