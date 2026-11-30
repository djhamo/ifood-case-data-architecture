"""Carregamento e validação dos contratos de dados."""

import logging
import re
from pathlib import Path
from typing import Any

import yaml
from pyspark.sql import DataFrame
from pyspark.sql.types import (
    DataType,
    DecimalType,
    DoubleType,
    IntegerType,
    StringType,
    StructField,
    StructType,
    TimestampNTZType,
)

from src.quality.schema_normalizer import validate_policy

LOGGER = logging.getLogger(__name__)


TYPE_MAPPING = {
    "integer": IntegerType,
    "double": DoubleType,
    "string": StringType,
    "timestamp_ntz": TimestampNTZType,
}


def load_contract(contract_path: str | Path) -> dict[str, Any]:
    """
    Carrega um contrato de dados armazenado em YAML.

    Args:
        contract_path: Caminho do arquivo de contrato.

    Returns:
        Configuração do contrato de dados.
    """

    path = Path(contract_path)

    if not path.is_file():
        raise FileNotFoundError(f"Contrato de dados não encontrado: {path}")

    LOGGER.info("Carregando contrato de dados: %s", path.name)

    with path.open(encoding="utf-8") as file:
        contract = yaml.safe_load(file)

    if not isinstance(contract, dict):
        raise ValueError("O contrato deve conter um objeto YAML.")

    if not contract.get("contract_version"):
        raise ValueError("A versão do contrato é obrigatória.")

    fields = contract.get("fields")

    if not isinstance(fields, list) or not fields:
        raise ValueError("O contrato não possui campos válidos.")

    for field in fields:
        if not isinstance(field, dict):
            raise ValueError("Definição de campo inválida.")

        if not {"name", "type", "required", "nullable"}.issubset(field):
            raise ValueError(f"Definição de campo incompleta: {field}")

        if not isinstance(field["name"], str):
            raise ValueError("O nome do campo deve ser textual.")

        if not field["name"].strip():
            raise ValueError("O nome do campo não pode ser vazio.")

        if not isinstance(field["required"], bool):
            raise ValueError("A obrigatoriedade deve ser booleana.")

        if not isinstance(field["nullable"], bool):
            raise ValueError("A nulabilidade deve ser booleana.")

        resolve_spark_type(field["type"])

    names = [field["name"] for field in fields]

    if len({name.casefold() for name in names}) != len(names):
        raise ValueError("O contrato possui campos duplicados.")

    LOGGER.info(
        "Contrato carregado com sucesso. Versão: %s",
        contract["contract_version"],
    )

    validate_policy(contract)
    return contract


def resolve_spark_type(type_name: str) -> DataType:
    """Converte um tipo do contrato em um tipo PySpark."""

    if not isinstance(type_name, str):
        raise ValueError("O tipo do campo deve ser textual.")

    normalized_type = type_name.lower().strip()

    if normalized_type in TYPE_MAPPING:
        return TYPE_MAPPING[normalized_type]()

    decimal_match = re.fullmatch(
        r"decimal\((\d+),\s*(\d+)\)",
        normalized_type,
    )

    if decimal_match:
        precision, scale = map(int, decimal_match.groups())

        if not 1 <= precision <= 38 or not 0 <= scale <= precision:
            raise ValueError(f"Tipo decimal inválido: {type_name}")

        return DecimalType(precision, scale)

    raise ValueError(f"Tipo de dado não suportado pelo contrato: {type_name}")


def build_spark_schema(contract: dict[str, Any]) -> StructType:
    """Constrói o schema de destino a partir do contrato."""

    fields = [
        StructField(
            name=field["name"],
            dataType=resolve_spark_type(field["type"]),
            nullable=field["nullable"],
            metadata={
                "description": field.get("description", ""),
                "contract_version": contract["contract_version"],
            },
        )
        for field in contract["fields"]
    ]

    return StructType(fields)


def validate_required_columns(
    dataframe: DataFrame,
    contract: dict[str, Any],
) -> None:
    """Valida a presença das colunas obrigatórias."""

    required_columns = {field["name"] for field in contract["fields"] if field["required"]}

    missing_columns = required_columns - set(dataframe.columns)

    if missing_columns:
        raise ValueError(f"Colunas obrigatórias não encontradas: {sorted(missing_columns)}")

    LOGGER.info("Colunas obrigatórias validadas com sucesso.")


def validate_target_types(
    dataframe: DataFrame,
    contract: dict[str, Any],
) -> None:
    """Valida os tipos do DataFrame padronizado."""

    validate_required_columns(dataframe, contract)

    expected_types = {field.name: field.dataType for field in build_spark_schema(contract)}

    actual_types = {field.name: field.dataType for field in dataframe.schema}

    mismatches = []

    for name, expected_type in expected_types.items():
        if name not in actual_types:
            continue

        actual_type = actual_types[name]

        if actual_type != expected_type:
            mismatches.append(
                f"{name}: esperado {expected_type.simpleString()}, "
                f"encontrado {actual_type.simpleString()}"
            )

    if mismatches:
        raise ValueError("Tipos incompatíveis com o contrato: " + "; ".join(mismatches))

    LOGGER.info("Tipos de dados validados com sucesso.")
