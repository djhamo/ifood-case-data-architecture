"""Inicialização centralizada dos recursos do projeto."""

import logging
import os
from importlib.resources import as_file
from typing import Any

from src.core.context import ProjectContext
from src.core.logging_config import configure_logging
from src.core.secrets import load_secrets
from src.core.settings import (
    config_resource,
    load_environment,
    load_settings,
)

LOGGER = logging.getLogger(__name__)


def bootstrap(
    app_name: str = "iFood Data Lakehouse",
    *,
    managed_session: Any = None,
    enable_spark: bool = False,
    enable_storage: bool = False,
) -> ProjectContext:
    """
    Inicializa os recursos necessários para uma execução.

    Args:
        app_name: Nome da aplicação.
        managed_session: Sessão gerenciada pelo Databricks.
        enable_spark: Indica a necessidade de processamento Spark.
        enable_storage: Indica a necessidade de Object Storage.

    Returns:
        Contexto contendo os recursos inicializados.
    """

    load_environment()

    from src.utils.spark_session import detect_environment

    environment = detect_environment()

    if os.getenv("DATABRICKS_RUNTIME_VERSION"):
        environment = "databricks"

    # 3. Carrega configurações e credenciais.
    load_secrets(
        environment=environment,
        enable_storage=enable_storage,
    )

    settings = load_settings(environment)

    configure_logging(settings.log_level)

    LOGGER.info("Inicializando projeto: %s", app_name)
    LOGGER.info("Ambiente identificado: %s", environment)

    spark_session = None
    storage_client = None

    if enable_spark:
        from src.utils.spark_session import get_spark_session

        LOGGER.info("Inicializando sessão Spark.")

        resource = config_resource("spark.yaml")

        with as_file(resource) as config_path:
            spark_session = get_spark_session(
                app_name=app_name,
                config_path=config_path,
                managed_session=(managed_session if environment == "databricks" else None),
            )

        LOGGER.info(
            "Sessão Spark inicializada. Versão: %s",
            spark_session.version,
        )

    if enable_storage:
        from src.storage.storage_factory import get_storage_client

        LOGGER.info("Inicializando cliente de armazenamento.")

        storage_client = get_storage_client()

        LOGGER.info("Cliente de armazenamento inicializado.")

    context = ProjectContext(
        app_name=app_name,
        settings=settings,
        spark=spark_session,
        storage=storage_client,
    )

    LOGGER.info("Inicialização do projeto concluída com sucesso.")

    return context
