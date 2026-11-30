"""Ingestão Bronze orientada pelo Manifest, com escritor único."""

import json
from datetime import date

from src.ingestion.source_profiler import stage_object
from src.monitoring.ingestion_manifest import DATASET, table_name, version_id
from src.quality.schema_normalizer import normalize_columns
from src.storage.object_keys import build_yellow_taxi_key

MIXED_FIELDS = {"RatecodeID", "passenger_count"}


def bronze_type(name, target):
    """Define tipos intermediários sem estreitar os valores numéricos."""
    if name in MIXED_FIELDS:
        return "string"
    if target == "integer":
        return "bigint"
    if target.startswith("decimal("):
        return "double"
    return target


def validate_selection(rows, contract, bucket):
    """Exige uma versão por competência e identidade consistente."""
    months = [r.source_month.isoformat()[:7] for r in rows]
    period = contract["source"]["period"]
    start = date.fromisoformat(period["start_month"] + "-01")
    end = date.fromisoformat(period["end_month"] + "-01")
    expected = []
    while start <= end:
        expected.append(start.isoformat()[:7])
        start = date(start.year + (start.month == 12), start.month % 12 + 1, 1)
    if sorted(months) != expected:
        raise ValueError("Seleção incompleta ou duplicada no Manifest.")
    for row, month in zip(rows, months, strict=True):
        key = build_yellow_taxi_key(
            row.source_month.year, row.source_month.month, row.checksum_sha256
        )
        if (
            row.source_month.day != 1
            or row.object_key != key
            or row.source_uri != f"s3://{bucket}/{key}"
            or row.ingestion_id != version_id(month, row.checksum_sha256)
            or row.contract_version != contract["contract_version"]
            or row.status not in {"REGISTERED", "FAILED", "SUCCEEDED"}
            or row.record_count < 0
        ):
            raise ValueError(f"Versão inválida ou execução pendente: {month}.")


def is_reconciled(
    spark,
    target: str,
    predicate: str,
    expected_records: int,
    ingestion_id: str,
) -> bool:
    """Valida a reconciliação dos registros persistidos na Bronze."""

    from pyspark.sql import functions as F

    if not spark.catalog.tableExists(target):
        return False

    data = spark.table(target).where(predicate)

    return (
        data.count() == expected_records
        and data.where(~F.col("_batch_id").eqNullSafe(ingestion_id)).count() == 0
    )


def ingest_bronze(ctx):
    """Processa versões selecionadas e reconcilia cada competência."""
    from pyspark.sql import functions as F

    if not ctx.is_databricks:
        raise RuntimeError("Execute a persistência no Databricks.")
    spark = ctx.require_spark()
    contract = ctx.load_contract()
    manifest = table_name(ctx.catalog)
    target = f"{ctx.catalog}.bronze.yellow_taxi_trips"
    rows = spark.sql(
        f"SELECT * FROM {manifest} WHERE dataset = '{DATASET}' "
        "AND is_selected = true ORDER BY source_month"
    ).collect()
    validate_selection(rows, contract, ctx.bucket)
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {ctx.catalog}.bronze")
    results = []
    for row in rows:
        month = row.source_month.isoformat()
        scope = f"ingestion_id = '{row.ingestion_id}' AND is_selected = true"
        predicate = f"_source_month = DATE '{month}'"

        if row.status == "SUCCEEDED" and is_reconciled(
            spark,
            target,
            predicate,
            row.record_count,
            row.ingestion_id,
        ):
            results.append((month, "SKIPPED", row.record_count))
            continue
        spark.sql(
            f"UPDATE {manifest} SET status = 'RUNNING', "
            "started_at = current_timestamp(), finished_at = NULL, "
            f"records_written = NULL, error_message = NULL WHERE {scope}"
        )
        try:
            with stage_object(ctx, row.object_key) as (path, spark_path):
                if path.stat().st_size != row.file_size_bytes:
                    raise ValueError("Tamanho do arquivo divergente.")
                raw = spark.read.parquet(spark_path)
                actual = [
                    {"name": f.name, "type": f.dataType.simpleString(), "nullable": f.nullable}
                    for f in raw.schema
                ]
                if actual != json.loads(row.source_schema_json):
                    raise ValueError("Schema divergente do profile homologado.")
                if raw.count() != row.record_count:
                    raise ValueError("Quantidade de origem divergente.")
                df = normalize_columns(raw, contract)
                fields = contract["fields"]
                df = df.select(
                    *(
                        F.col(f["name"]).cast(bronze_type(f["name"], f["type"])).alias(f["name"])
                        for f in fields
                    )
                )
                df = (
                    df.withColumn(
                        "_record_hash",
                        F.sha2(
                            F.to_json(F.struct(*df.columns), {"ignoreNullFields": "false"}), 256
                        ),
                    )
                    .withColumn("_source_file", F.lit(row.object_key))
                    .withColumn("_source_month", F.lit(month).cast("date"))
                    .withColumn("_source_checksum", F.lit(row.checksum_sha256))
                    .withColumn("_batch_id", F.lit(row.ingestion_id))
                    .withColumn("_schema_version", F.lit(row.contract_version))
                    .withColumn("_ingested_at", F.current_timestamp())
                )
                if not spark.catalog.tableExists(target):
                    ddl = ", ".join(f"`{f.name}` {f.dataType.simpleString()}" for f in df.schema)
                    spark.sql(f"CREATE TABLE IF NOT EXISTS {target} ({ddl}) USING DELTA")
                (
                    df.write.format("delta")
                    .mode("overwrite")
                    .option("replaceWhere", predicate)
                    .saveAsTable(target)
                )
                if not is_reconciled(
                    spark,
                    target,
                    predicate,
                    row.record_count,
                    row.ingestion_id,
                ):
                    raise RuntimeError("Reconciliação Bronze divergente.")
            spark.sql(
                f"UPDATE {manifest} SET status = 'SUCCEEDED', "
                f"records_written = {row.record_count}, finished_at = current_timestamp() "
                f"WHERE {scope}"
            )
            results.append((month, "SUCCEEDED", row.record_count))
        except Exception:
            spark.sql(
                f"UPDATE {manifest} SET status = 'FAILED', "
                "error_message = 'Falha na ingestão; consulte o log da execução', "
                f"finished_at = current_timestamp() WHERE {scope}"
            )
            raise
    return results
