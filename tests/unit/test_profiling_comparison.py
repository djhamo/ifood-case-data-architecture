"""Testes da comparação de evidências."""

from copy import deepcopy

import pytest

from src.ingestion.profiling_comparison import MONTHS, compare_reports


def fixture_report(env):
    fields = [{"name": "VendorID", "type": "int", "nullable": True}]
    return {
        "environment": env,
        "run_id": env,
        "contract_version": "1.0.0",
        "errors": [],
        "files_profiled": 5,
        "total_records": 50,
        "files": [
            {
                "source_month": m,
                "sha256": "a" * 64,
                "object_key": f"landing/{m}/sha256={'a' * 64}/file.parquet",
                "file_size_bytes": 100,
                "record_count": 10,
                "row_group_count": 1,
                "parquet_fields": fields,
                "arrow_fields": fields,
                "spark_fields": fields,
            }
            for m in MONTHS
        ],
    }


CONTRACT = {
    "contract_version": "1.0.0",
    "fields": [{"name": "VendorID", "type": "integer", "required": True}],
}


def test_equivalent():
    result = compare_reports(fixture_report("local"), fixture_report("databricks"), CONTRACT)
    assert result["status"] == "EQUIVALENTE"
    assert result["contract_status"] == "ESTRUTURA COMPATÍVEL"


def test_divergent_size():
    right = fixture_report("databricks")
    right["files"][0]["file_size_bytes"] += 1
    assert compare_reports(fixture_report("local"), right, CONTRACT)["status"] == "DIVERGENTE"


def test_incomplete():
    right = fixture_report("databricks")
    right["files"].pop()
    with pytest.raises(ValueError):
        compare_reports(fixture_report("local"), right, CONTRACT)


def test_conversion():
    contract = deepcopy(CONTRACT)
    contract["fields"][0]["type"] = "double"
    contract["type_compatibility"] = {"double": ["int"]}
    result = compare_reports(fixture_report("local"), fixture_report("databricks"), contract)
    assert result["contract_status"] == "REVISAR CONVERSÕES"


def test_missing_column():
    contract = deepcopy(CONTRACT)
    contract["fields"][0]["name"] = "total_amount"
    result = compare_reports(fixture_report("local"), fixture_report("databricks"), contract)
    assert result["contract_status"] == "BLOQUEADO"
