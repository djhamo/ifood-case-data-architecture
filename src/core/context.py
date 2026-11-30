"""Contexto compartilhado de execução do projeto."""

from dataclasses import dataclass
from importlib.resources import as_file
from typing import Any

from src.core.settings import (
    ProjectSettings,
    config_resource,
    load_yaml,
)


@dataclass(frozen=True)
class ProjectContext:
    """Agrupa os recursos inicializados pelo projeto."""

    app_name: str
    settings: ProjectSettings
    spark: Any = None
    storage: Any = None

    @property
    def environment(self) -> str:
        """Retorna o ambiente de execução."""

        return self.settings.environment

    @property
    def is_databricks(self) -> bool:
        """Identifica a execução no Databricks."""

        return self.environment == "databricks"

    @property
    def bucket(self) -> str:
        """Retorna o bucket configurado."""

        if not self.settings.storage_bucket:
            raise RuntimeError("O bucket de armazenamento não foi configurado.")

        return self.settings.storage_bucket

    @property
    def catalog(self) -> str:
        """Retorna o catálogo configurado."""

        return self.settings.catalog

    def load_config(
        self,
        relative_path: str,
    ) -> dict[str, Any]:
        """Carrega uma configuração do projeto."""

        return load_yaml(relative_path)

    def load_contract(
        self,
        contract_name: str = "yellow_taxi_v1.yaml",
    ) -> dict[str, Any]:
        """Carrega e valida um contrato de dados."""

        from src.utils.data_contract import load_contract

        resource = config_resource(f"contracts/{contract_name}")

        with as_file(resource) as contract_path:
            return load_contract(contract_path)

    def require_spark(self):
        """Retorna a sessão Spark ou informa sua ausência."""

        if self.spark is None:
            raise RuntimeError("A sessão Spark não foi inicializada.")

        return self.spark

    def require_storage(self):
        """Retorna o cliente de armazenamento inicializado."""

        if self.storage is None:
            raise RuntimeError("O cliente de armazenamento não foi inicializado.")

        return self.storage
