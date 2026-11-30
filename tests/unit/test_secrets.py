"""Testes unitários do gerenciamento de credenciais."""

import pytest

from src.core.secrets import (
    SECRET_MAPPING,
    validate_storage_settings,
)


@pytest.fixture
def storage_settings(monkeypatch):
    """Configura credenciais fictícias de armazenamento."""

    settings = {
        "STORAGE_BUCKET": "ifood-test",
        "STORAGE_ENDPOINT_URL": "https://test.r2.cloudflarestorage.com",
        "AWS_ACCESS_KEY_ID": "test-access-key",
        "AWS_SECRET_ACCESS_KEY": "test-secret-key",
    }

    for name, value in settings.items():
        monkeypatch.setenv(name, value)

    return settings


def test_valid_storage_settings(storage_settings):
    """Valida configurações completas de armazenamento."""

    validate_storage_settings()


@pytest.mark.parametrize("variable", list(SECRET_MAPPING))
def test_missing_storage_setting(
    monkeypatch,
    storage_settings,
    variable,
):
    """Valida a ausência de uma configuração obrigatória."""

    monkeypatch.delenv(variable, raising=False)

    with pytest.raises(ValueError, match=variable):
        validate_storage_settings()


@pytest.mark.parametrize("variable", list(SECRET_MAPPING))
def test_empty_storage_setting(
    monkeypatch,
    storage_settings,
    variable,
):
    """Valida configurações obrigatórias vazias."""

    monkeypatch.setenv(variable, "")

    with pytest.raises(ValueError, match=variable):
        validate_storage_settings()


def test_all_storage_settings_missing(monkeypatch):
    """Valida a ausência de todas as configurações."""

    for variable in SECRET_MAPPING:
        monkeypatch.delenv(variable, raising=False)

    with pytest.raises(ValueError) as error:
        validate_storage_settings()

    for variable in SECRET_MAPPING:
        assert variable in str(error.value)
