"""Testes unitários das funções independentes do Spark."""

import hashlib

from src.ingestion.source_profiler import compare_columns, compare_months, sha256_file


def test_checksum(tmp_path):
    path = tmp_path / "sample.parquet"
    path.write_bytes(b"abc")
    assert sha256_file(path) == hashlib.sha256(b"abc").hexdigest()


def test_column_case():
    result = compare_columns(["airport_fee"], ["Airport_fee"])
    assert result["missing"] == ["Airport_fee"]
    assert result["unexpected"] == ["airport_fee"]


def test_column_order():
    assert not compare_columns(["b", "a"], ["a", "b"])["order_matches"]


def test_empty_profiles():
    assert compare_months([]) == []


def test_schema_change():
    first = dict(source_month="2023-01", arrow_fields=[], parquet_fields=[], spark_fields=[])
    second = dict(first, source_month="2023-02", arrow_fields=[{"name": "a"}])
    assert not compare_months([first, second])[1]["arrow_schema_matches"]
