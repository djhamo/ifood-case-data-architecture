"""Transformação Silver por competência, com escritor único."""

from uuid import uuid4

from src.monitoring.data_quality_results import write_metrics
from src.monitoring.ingestion_manifest import DATASET, table_name
from src.monitoring.pipeline_runs import finish_run, start_run
from src.pipelines.bronze import bronze_type, validate_selection
from src.quality.quarantine import split_records
from src.quality.validator import classify


def validate_schema(df, contract):
    """Bloqueia divergências estruturais antes da transformação."""
    expected = {f["name"]: bronze_type(f["name"], f["type"]) for f in contract["fields"]}
    expected.update(
        dict(
            _source_file="string",
            _source_month="date",
            _source_checksum="string",
            _batch_id="string",
            _ingested_at="timestamp",
            _record_hash="string",
            _schema_version="string",
        )
    )
    actual = {f.name: f.dataType.simpleString() for f in df.schema}
    if actual != expected:
        raise ValueError("DQ-001/DQ-002: schema Bronze divergente.")


def replace_month(spark, df, table, predicate):
    """Substitui exclusivamente a competência, inclusive quando vazia."""
    if not spark.catalog.tableExists(table):
        ddl = ", ".join(f"`{f.name}` {f.dataType.simpleString()}" for f in df.schema)
        spark.sql(f"CREATE TABLE IF NOT EXISTS {table} ({ddl}) USING DELTA")
    df.write.format("delta").mode("overwrite").option("replaceWhere", predicate).saveAsTable(table)


def ingest_silver(ctx):
    """Reprocessa competências selecionadas e reconcilia as duas saídas."""
    from pyspark.sql import functions as F

    if not ctx.is_databricks:
        raise RuntimeError("Execute a persistência no Databricks.")
    spark, contract = ctx.require_spark(), ctx.load_contract()
    catalog = ctx.catalog
    manifest = table_name(catalog)
    rows = spark.sql(
        f"""
        SELECT *
        FROM {manifest}
        WHERE dataset = '{DATASET}'
            AND is_selected = true
        ORDER BY source_month
        """
    ).collect()
    validate_selection(rows, contract, ctx.bucket)
    if any(r.status != "SUCCEEDED" for r in rows):
        raise ValueError("Bronze ainda não homologada para todas as versões.")
    bronze = spark.table(f"{catalog}.bronze.yellow_taxi_trips")
    validate_schema(bronze, contract)
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.silver")
    silver, quarantine = (
        f"{catalog}.silver.yellow_taxi_trips",
        f"{catalog}.silver.quarantined_trips",
    )
    runs, metrics = (
        f"{catalog}.monitoring.pipeline_runs",
        f"{catalog}.monitoring.data_quality_results",
    )
    results = []
    for row in rows:
        month, run_id = row.source_month.isoformat(), uuid4().hex
        predicate = f"_source_month = DATE '{month}'"
        raw = bronze.where(predicate)
        if (
            raw.count() != row.record_count
            or raw.where(
                ~F.col("_batch_id").eqNullSafe(row.ingestion_id)
                | ~F.col("_source_checksum").eqNullSafe(row.checksum_sha256)
            ).count()
        ):
            raise ValueError(f"Bronze divergente: {month}.")
        start_run(spark, runs, run_id, month, row.ingestion_id)
        try:
            classified = classify(raw, contract, run_id)
            accepted, rejected = split_records(classified)
            good, bad = accepted.count(), rejected.count()
            if good + bad != row.record_count:
                raise RuntimeError("Reconciliação anterior à escrita divergente.")
            replace_month(spark, accepted, silver, predicate)
            replace_month(spark, rejected, quarantine, predicate)
            for target, expected in ((silver, good), (quarantine, bad)):
                persisted = spark.table(target).where(predicate)
                if (
                    persisted.count() != expected
                    or persisted.where(~F.col("_validation_run_id").eqNullSafe(run_id)).count()
                ):
                    raise RuntimeError(f"Reconciliação divergente: {target}.")
            write_metrics(classified, metrics, run_id, month, row.record_count, contract)
            finish_run(spark, runs, run_id, "SUCCEEDED", (row.record_count, good, bad))
            results.append((month, run_id, good, bad))
        except Exception:
            finish_run(spark, runs, run_id, "FAILED")
            raise
    return results
