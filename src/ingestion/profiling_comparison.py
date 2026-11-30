"""Compara evidências estruturais dos ambientes de processamento."""

import json
import re
from datetime import UTC, datetime
from uuid import uuid4

MONTHS = tuple(f"2023-{month:02d}" for month in range(1, 6))
FIELDS = (
    "object_key",
    "sha256",
    "file_size_bytes",
    "record_count",
    "row_group_count",
    "parquet_fields",
    "arrow_fields",
    "spark_fields",
)


def index_report(report: dict, environment: str) -> dict:
    """Rejeita relatórios incompletos ou estruturalmente inconsistentes."""
    if report.get("environment") != environment or report.get("errors") != []:
        raise ValueError("Ambiente incorreto ou relatório com erros.")
    files = report.get("files", [])
    indexed = {item["source_month"]: item for item in files}
    if len(files) != 5 or set(indexed) != set(MONTHS) or report.get("files_profiled") != 5:
        raise ValueError("Relatório não contém exatamente as cinco competências.")
    if not report.get("contract_version") or not report.get("run_id"):
        raise ValueError("Identificação do relatório ausente.")
    for month, item in indexed.items():
        if any(field not in item for field in FIELDS):
            raise ValueError(f"Metadados ausentes: {month}.")
        if not re.fullmatch(r"[a-f0-9]{64}", item["sha256"]):
            raise ValueError(f"Checksum inválido: {month}.")
        if f"/sha256={item['sha256']}/" not in item["object_key"]:
            raise ValueError(f"Chave incompatível com checksum: {month}.")
        for field in ("record_count", "file_size_bytes", "row_group_count"):
            if type(item[field]) is not int or item[field] <= 0:
                raise ValueError(f"Metadado inválido: {month}, {field}.")
        for field in ("parquet_fields", "arrow_fields", "spark_fields"):
            if not isinstance(item[field], list) or not item[field]:
                raise ValueError(f"Schema ausente: {month}, {field}.")
    if report.get("total_records") != sum(item["record_count"] for item in files):
        raise ValueError("Total de registros inconsistente.")
    return indexed


def read_report(storage, bucket: str, key: str) -> dict:
    """Lê um relatório JSON e libera a conexão HTTP."""
    body = storage.get_object(Bucket=bucket, Key=key)["Body"]
    try:
        return json.loads(body.read())
    finally:
        body.close()


def select_reports(storage, bucket: str) -> dict:
    """Seleciona a execução completa mais recente de cada ambiente."""
    selected = {}
    paginator = storage.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=bucket, Prefix="monitoring/profiling/"):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            if not key.endswith(".json"):
                continue
            try:
                report = read_report(storage, bucket, key)
                env = report.get("environment")
                if env not in ("local", "databricks"):
                    continue
                index_report(report, env)
            except (ValueError, KeyError, TypeError, AttributeError):
                continue
            rank = (obj["LastModified"], key)
            if env not in selected or rank > selected[env][0]:
                selected[env] = (rank, key)
    if set(selected) != {"local", "databricks"}:
        raise ValueError("Não foram encontrados relatórios completos nos dois ambientes.")
    return {env: value[1] for env, value in selected.items()}


def compare_reports(local: dict, databricks: dict, contract: dict) -> dict:
    """Compara arquivos e identifica conversões que exigem revisão."""
    left = index_report(local, "local")
    right = index_report(databricks, "databricks")
    version = contract["contract_version"]
    version_matches = local["contract_version"] == databricks["contract_version"] == version
    expected = {field["name"]: field for field in contract["fields"]}
    comparisons, reviews = [], []
    for month in MONTHS:
        checks = {field: left[month][field] == right[month][field] for field in FIELDS}
        comparisons.append({"source_month": month, "checks": checks})
        for env, item in (("local", left[month]), ("databricks", right[month])):
            actual = {field["name"]: field for field in item["spark_fields"]}
            missing = sorted(
                name for name, field in expected.items() if field["required"] and name not in actual
            )
            unexpected = sorted(set(actual) - set(expected))
            conversions = []
            for name in sorted(set(actual) & set(expected)):
                target = expected[name]["type"].replace(" ", "").replace("integer", "int")
                if actual[name]["type"] != target:
                    conversions.append(
                        {"name": name, "source": actual[name]["type"], "target": target}
                    )
            reviews.append(
                {
                    "environment": env,
                    "source_month": month,
                    "missing": missing,
                    "unexpected": unexpected,
                    "conversions": conversions,
                }
            )
    equivalent = version_matches and all(all(row["checks"].values()) for row in comparisons)
    blocked = any(row["missing"] or row["unexpected"] for row in reviews)
    conversion_needed = any(row["conversions"] for row in reviews)
    return {
        "run_id": uuid4().hex,
        "generated_at": datetime.now(UTC).isoformat(),
        "contract_version": version,
        "contract_version_matches": version_matches,
        "source_runs": {"local": local["run_id"], "databricks": databricks["run_id"]},
        "status": "EQUIVALENTE" if equivalent else "DIVERGENTE",
        "contract_status": "BLOQUEADO"
        if blocked or not equivalent
        else ("REVISAR CONVERSÕES" if conversion_needed else "ESTRUTURA COMPATÍVEL"),
        "comparisons": comparisons,
        "contract_reviews": reviews,
        "total_records": {
            "local": local["total_records"],
            "databricks": databricks["total_records"],
        },
    }
