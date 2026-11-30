"""Registro de versões homologadas e seleção explícita para ingestão."""

import hashlib
import json
import re
from datetime import date

from src.ingestion.profiling_comparison import compare_reports, index_report, read_report
from src.storage.object_keys import build_yellow_taxi_key

DATASET = "yellow_taxi_trips"
COLUMNS = (
    "ingestion_id STRING, dataset STRING, source_month DATE, object_key STRING, "
    "source_uri STRING, checksum_sha256 STRING, file_size_bytes BIGINT, "
    "record_count BIGINT, source_schema_json STRING, contract_version STRING, "
    "profile_run_id STRING, validation_run_id STRING, status STRING, "
    "is_selected BOOLEAN, registered_at TIMESTAMP, started_at TIMESTAMP, "
    "finished_at TIMESTAMP, records_written BIGINT, error_message STRING"
)


def table_name(catalog):
    """Valida o identificador antes de construir SQL."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", catalog):
        raise ValueError("Catálogo inválido.")
    return f"{catalog}.monitoring.ingestion_manifest"


def version_id(month, checksum):
    """Identidade estável da versão física, independente da execução."""
    return hashlib.sha256(f"{DATASET}:{month}:{checksum}".encode()).hexdigest()


def build_candidates(local, remote, contract, evidence, bucket):
    """Reavalia metadados existentes, sem ler os arquivos Parquet."""
    review = compare_reports(local, remote, contract)
    for key in (
        "contract_version",
        "source_runs",
        "comparisons",
        "contract_reviews",
        "total_records",
        "status",
        "contract_status",
        "profile_versions_compatible",
    ):
        if review[key] != evidence.get(key):
            raise ValueError(f"Evidência divergente: {key}.")
    if review["status"] != "EQUIVALENTE" or review["contract_status"] == "BLOQUEADO":
        raise ValueError("Estrutura não homologada.")
    if not evidence.get("run_id"):
        raise ValueError("Identificador da homologação ausente.")
    rows = []
    for month, item in sorted(index_report(local, "local").items()):
        year, number = map(int, month.split("-"))
        checksum = item["sha256"]
        key = build_yellow_taxi_key(year, number, checksum)
        if key != item["object_key"]:
            raise ValueError("Chave de origem inválida.")
        rows.append(
            (
                version_id(month, checksum),
                DATASET,
                date(year, number, 1),
                key,
                f"s3://{bucket}/{key}",
                checksum,
                item["file_size_bytes"],
                item["record_count"],
                json.dumps(item["spark_fields"], sort_keys=True),
                contract["contract_version"],
                local["run_id"],
                evidence["run_id"],
            )
        )
    return rows


def load_candidates(ctx, evidence_key):
    """Recupera evidência e profiles explicitamente identificados."""
    storage, bucket = ctx.require_storage(), ctx.bucket
    evidence = read_report(storage, bucket, evidence_key)
    profiles = {}
    for env in ("local", "databricks"):
        run = evidence["source_runs"][env]
        key = f"monitoring/profiling/{run}.json"
        if evidence["source_keys"][env] != key:
            raise ValueError("Chave do profile divergente.")
        profiles[env] = read_report(storage, bucket, key)
    rows = build_candidates(
        profiles["local"], profiles["databricks"], ctx.load_contract(), evidence, bucket
    )
    for row in rows:
        head = storage.head_object(Bucket=bucket, Key=row[3])
        if head["ContentLength"] != row[6] or head.get("Metadata", {}).get("sha256") != row[5]:
            raise ValueError(f"Metadados do objeto divergentes: {row[3]}.")
    return rows


def ensure_table(spark, catalog):
    """Cria a tabela e recusa estruturas legadas sem migração explícita."""
    name = table_name(catalog)
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.monitoring")
    spark.sql(f"CREATE TABLE IF NOT EXISTS {name} ({COLUMNS}) USING DELTA")
    expected = [part.split()[0] for part in COLUMNS.split(", ")]
    if spark.table(name).columns != expected:
        raise RuntimeError("Manifest legado: faça backup e migração antes de continuar.")
    return name


def register_candidates(spark, name, rows):
    """Insere versões novas sem alterar estados de versões existentes."""
    from uuid import uuid4

    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*\.monitoring\.ingestion_manifest", name):
        raise ValueError("Tabela inválida.")
    schema = COLUMNS.split(", status STRING")[0]
    view = f"manifest_candidates_{uuid4().hex}"
    spark.createDataFrame(rows, schema).createOrReplaceTempView(view)
    fields = [part.split()[0] for part in schema.split(", ")]
    try:
        spark.sql(f"""MERGE INTO {name} t USING {view} s
            ON t.ingestion_id = s.ingestion_id
            WHEN NOT MATCHED THEN INSERT ({", ".join(fields)}, status, is_selected, registered_at)
            VALUES ({", ".join("s." + f for f in fields)}, 'REGISTERED', false, current_timestamp())
        """)
    finally:
        spark.catalog.dropTempView(view)


def select_version(spark, name, month, ingestion_id):
    """Seleciona uma versão por competência; executar com escritor único."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*\.monitoring\.ingestion_manifest", name):
        raise ValueError("Tabela inválida.")
    if not re.fullmatch(r"[a-f0-9]{64}", ingestion_id):
        raise ValueError("Identificador inválido.")
    day = date.fromisoformat(month + "-01")
    scope = f"dataset = '{DATASET}' AND source_month = DATE '{day}'"
    rows = spark.sql(f"SELECT ingestion_id, status FROM {name} WHERE {scope}").collect()
    if sum(r.ingestion_id == ingestion_id for r in rows) != 1:
        raise ValueError("Versão inexistente ou duplicada.")
    if any(r.status == "RUNNING" for r in rows):
        raise RuntimeError("Existe ingestão em andamento.")
    spark.sql(f"UPDATE {name} SET is_selected = (ingestion_id = '{ingestion_id}') WHERE {scope}")
