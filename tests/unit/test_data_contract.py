"""Testes unitários dos contratos de dados."""

from pathlib import Path

import pytest
from pyspark.sql.types import (
    DecimalType,
    IntegerType,
    TimestampNTZType,
)

from src.utils.data_contract import (
    build_spark_schema,
    load_contract,
    resolve_spark_type,
)

CONTRACT_PATH = Path(__file__).resolve().parents[2] / "config" / "contracts" / "yellow_taxi_v1.yaml"

pytestmark = pytest.mark.unit


def test_load_contract():
    """Valida o carregamento do contrato YAML."""

    contract = load_contract(CONTRACT_PATH)

    assert contract["contract_version"] == "1.0.0"
    assert contract["dataset"]["name"] == "yellow_taxi_trips"


def test_contract_field_count():
    """Valida a quantidade de campos de origem."""

    contract = load_contract(CONTRACT_PATH)

    assert len(contract["fields"]) == 19


def test_required_business_fields():
    """Valida os campos obrigatórios do desafio."""

    contract = load_contract(CONTRACT_PATH)

    expected_fields = {
        "VendorID",
        "passenger_count",
        "total_amount",
        "tpep_pickup_datetime",
        "tpep_dropoff_datetime",
    }

    schema = build_spark_schema(contract)

    assert expected_fields.issubset(schema.fieldNames())


def test_monetary_precision():
    """Valida a precisão dos campos monetários."""

    contract = load_contract(CONTRACT_PATH)
    schema = build_spark_schema(contract)

    assert schema["total_amount"].dataType == DecimalType(18, 2)


def test_passenger_count_type():
    """Valida o tipo da quantidade de passageiros."""

    schema = build_spark_schema(load_contract(CONTRACT_PATH))

    assert schema["passenger_count"].dataType == IntegerType()


def test_timestamp_type():
    """Valida a representação temporal das viagens."""

    schema = build_spark_schema(load_contract(CONTRACT_PATH))

    assert schema["tpep_pickup_datetime"].dataType == TimestampNTZType()

    assert schema["tpep_dropoff_datetime"].dataType == TimestampNTZType()


def test_missing_contract():
    """Valida o tratamento de contratos inexistentes."""

    with pytest.raises(FileNotFoundError):
        load_contract("contrato_inexistente.yaml")


def test_unsupported_type():
    """Valida o tratamento de tipos não suportados."""

    with pytest.raises(ValueError):
        resolve_spark_type("unsupported_type")


def test_invalid_decimal_type():
    """Valida a rejeição de tipos decimais inválidos."""

    with pytest.raises(ValueError):
        resolve_spark_type("decimal(2,5)")
