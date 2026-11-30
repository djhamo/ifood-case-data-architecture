"""Testes da identidade e dos identificadores do manifesto."""

import pytest

from src.monitoring.ingestion_manifest import table_name, version_id


def test_version_id_stable():
    assert version_id("2023-01", "a" * 64) == version_id("2023-01", "a" * 64)


def test_version_id_changes():
    assert version_id("2023-01", "a" * 64) != version_id("2023-01", "b" * 64)
    assert version_id("2023-01", "a" * 64) != version_id("2023-02", "a" * 64)


def test_table_name():
    assert table_name("ifood_case") == "ifood_case.monitoring.ingestion_manifest"
    with pytest.raises(ValueError):
        table_name("invalid; DROP TABLE")
