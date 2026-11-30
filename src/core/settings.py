"""Gerenciamento centralizado das configurações do projeto."""

import logging
import os
from dataclasses import dataclass
from importlib.resources import files
from typing import Any

import yaml
from dotenv import load_dotenv

LOGGER = logging.getLogger(__name__)


@dataclass(frozen=True)
class ProjectSettings:
    """Configurações gerais do ambiente de execução."""

    environment: str
    app_env: str
    log_level: str
    catalog: str
    storage_bucket: str | None
    storage_endpoint_url: str | None


def load_environment() -> None:
    """Carrega as variáveis de ambiente sem sobrescrever valores."""

    env_file = os.getenv("IFOOD_ENV_FILE")

    if env_file:
        load_dotenv(
            dotenv_path=env_file,
            override=False,
        )
    else:
        load_dotenv(override=False)


def load_settings(environment: str) -> ProjectSettings:
    """Carrega as configurações gerais do projeto."""

    load_environment()

    return ProjectSettings(
        environment=environment,
        app_env=os.getenv("APP_ENV", "development"),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
        catalog=os.getenv(
            "DATABRICKS_CATALOG",
            "ifood_case",
        ),
        storage_bucket=os.getenv("STORAGE_BUCKET"),
        storage_endpoint_url=os.getenv("STORAGE_ENDPOINT_URL"),
    )


def config_resource(relative_path: str):
    """Localiza um recurso de configuração do pacote."""

    resource = files("config").joinpath(relative_path)

    if not resource.is_file():
        raise FileNotFoundError(f"Configuração não encontrada: {relative_path}")

    return resource


def load_yaml(relative_path: str) -> dict[str, Any]:
    """Carrega uma configuração YAML do pacote."""

    resource = config_resource(relative_path)

    with resource.open("r", encoding="utf-8") as file:
        configuration = yaml.safe_load(file)

    if not isinstance(configuration, dict):
        raise ValueError(f"Configuração YAML inválida: {relative_path}")

    LOGGER.info(
        "Configuração carregada: %s",
        relative_path,
    )

    return configuration
