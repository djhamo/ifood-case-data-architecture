"""Testes unitários da inicialização centralizada."""

from unittest.mock import patch

import pytest

from src.core.bootstrap import bootstrap
from src.core.settings import load_yaml

pytestmark = pytest.mark.unit


def test_bootstrap_without_resources():
    """Valida a inicialização sem recursos externos."""

    ctx = bootstrap(
        app_name="Teste do Bootstrap",
    )

    assert ctx.app_name == "Teste do Bootstrap"
    assert ctx.spark is None
    assert ctx.storage is None


def test_load_packaged_configuration():
    """Valida o acesso às configurações do pacote."""

    configuration = load_yaml("storage.yaml")

    assert "storage" in configuration


def test_load_contract():
    """Valida o carregamento do contrato de dados."""

    ctx = bootstrap()

    contract = ctx.load_contract()

    assert isinstance(contract, dict)
    assert "contract_version" in contract
    assert isinstance(contract["contract_version"], str)
    assert contract["contract_version"].strip()
    assert "dataset" in contract
    assert "fields" in contract
    assert len(contract["fields"]) > 0


def test_missing_configuration():
    """Valida o tratamento de configuração inexistente."""

    with pytest.raises(FileNotFoundError):
        load_yaml("inexistente.yaml")


def test_environment_override(monkeypatch):
    """Valida a prioridade das variáveis de ambiente."""

    monkeypatch.setenv(
        "DATABRICKS_CATALOG",
        "ifood_test",
    )

    ctx = bootstrap()

    assert ctx.catalog == "ifood_test"


def test_storage_initialization(monkeypatch):
    """Valida a inicialização seletiva do armazenamento."""

    # Garante a execução no ambiente local.
    monkeypatch.setenv("SPARK_ENV", "local")
    monkeypatch.delenv("DATABRICKS_RUNTIME_VERSION", raising=False)

    # Configura valores fictícios para o teste unitário.
    monkeypatch.setenv("STORAGE_PROVIDER", "s3")
    monkeypatch.setenv("STORAGE_BUCKET", "ifood-test")
    monkeypatch.setenv("STORAGE_REGION", "auto")
    monkeypatch.setenv(
        "STORAGE_ENDPOINT_URL",
        "https://test.r2.cloudflarestorage.com",
    )
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "test-access-key")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "test-secret-key")

    with patch("src.storage.storage_factory.get_storage_client") as factory:
        ctx = bootstrap(enable_storage=True)

        factory.assert_called_once()

        assert ctx.storage is factory.return_value
        assert ctx.bucket == "ifood-test"
        assert ctx.spark is None
        assert ctx.environment == "local"


def test_spark_initialization():
    """Valida a inicialização seletiva do Spark."""

    with patch("src.utils.spark_session.get_spark_session") as factory:
        ctx = bootstrap(
            enable_spark=True,
        )

        assert ctx.spark is factory.return_value
        assert ctx.storage is None

        factory.assert_called_once()


def test_managed_session_reuse(monkeypatch):
    """Valida o encaminhamento da sessão gerenciada."""

    monkeypatch.setenv(
        "DATABRICKS_RUNTIME_VERSION",
        "test",
    )

    managed_session = object()

    with patch("src.utils.spark_session.get_spark_session") as factory:
        ctx = bootstrap(
            managed_session=managed_session,
            enable_spark=True,
        )

        assert ctx.is_databricks

        assert factory.call_args.kwargs["managed_session"] is managed_session


def test_require_spark_without_initialization():
    """Valida a ausência de uma sessão Spark."""

    ctx = bootstrap()

    with pytest.raises(RuntimeError):
        ctx.require_spark()


def test_require_storage_without_initialization():
    """Valida a ausência do cliente de armazenamento."""

    ctx = bootstrap()

    with pytest.raises(RuntimeError):
        ctx.require_storage()
