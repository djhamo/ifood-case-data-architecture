"""Carregamento de configurações e credenciais por ambiente."""

import logging
import os

from dotenv import load_dotenv

LOGGER = logging.getLogger(__name__)

SECRET_MAPPING = {
    "STORAGE_BUCKET": "storage-bucket",
    "STORAGE_ENDPOINT_URL": "storage-endpoint-url",
    "AWS_ACCESS_KEY_ID": "aws-access-key-id",
    "AWS_SECRET_ACCESS_KEY": "aws-secret-access-key",
}

DEFAULT_SETTINGS = {
    "STORAGE_PROVIDER": "s3",
    "STORAGE_REGION": "auto",
    "DATABRICKS_CATALOG": "ifood_case",
    "APP_ENV": "development",
    "LOG_LEVEL": "INFO",
}


def load_secrets(
    environment: str,
    *,
    enable_storage: bool = False,
) -> None:
    """Carrega configurações e credenciais do ambiente."""

    if environment == "databricks":
        if enable_storage:
            load_databricks_secrets()

    else:
        load_dotenv(override=False)

    # Preserva configurações previamente definidas.
    for name, value in DEFAULT_SETTINGS.items():
        os.environ.setdefault(name, value)

    if enable_storage:
        validate_storage_settings()

    LOGGER.info(
        "Configurações carregadas para o ambiente: %s",
        environment,
    )


def load_databricks_secrets() -> None:
    """Recupera credenciais do Databricks Secret Scope."""

    from databricks.sdk import WorkspaceClient

    workspace = WorkspaceClient()

    scope = os.getenv(
        "DATABRICKS_SECRET_SCOPE",
        "ifood-case",
    )

    import base64

    for variable, secret_key in SECRET_MAPPING.items():
        # Preserva variáveis previamente configuradas.
        if os.getenv(variable):
            continue

        response = workspace.secrets.get_secret(
            scope=scope,
            key=secret_key,
        )

        if not response.value:
            raise ValueError(f"Secret não encontrado ou vazio: {secret_key}")

        os.environ[variable] = base64.b64decode(response.value).decode("utf-8")

        LOGGER.info(
            "Configuração recuperada: %s",
            variable,
        )


def validate_storage_settings() -> None:
    """Valida a presença das configurações obrigatórias."""

    missing = [name for name in SECRET_MAPPING if not os.getenv(name)]

    if missing:
        raise ValueError("Configurações de armazenamento ausentes: " + ", ".join(missing))

    LOGGER.info("Configurações de armazenamento validadas.")
