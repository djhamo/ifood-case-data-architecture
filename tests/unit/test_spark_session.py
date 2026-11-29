import pytest

from src.utils.spark_session import detect_environment, load_settings, resolve_jars


def test_detect_local(monkeypatch):
    monkeypatch.delenv("DATABRICKS_RUNTIME_VERSION", raising=False)
    monkeypatch.setenv("SPARK_ENV", "auto")
    assert detect_environment() == "local"


def test_detect_databricks(monkeypatch):
    monkeypatch.setenv("SPARK_ENV", "auto")
    monkeypatch.setenv("DATABRICKS_RUNTIME_VERSION", "test")
    assert detect_environment() == "databricks"


def test_invalid_environment(monkeypatch):
    monkeypatch.setenv("SPARK_ENV", "invalid")
    with pytest.raises(ValueError):
        detect_environment()


def test_config_override(monkeypatch):
    monkeypatch.setenv("SPARK_SHUFFLE_PARTITIONS", "4")
    assert load_settings()["shuffle_partitions"] == 4


def test_missing_jars(monkeypatch, tmp_path):
    monkeypatch.setenv("DELTA_JARS_DIR", str(tmp_path))
    with pytest.raises(FileNotFoundError):
        resolve_jars(load_settings())
