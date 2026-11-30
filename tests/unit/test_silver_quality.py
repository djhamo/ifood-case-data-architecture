import os
import sys

import pytest

from src.quality.type_converter import convert_fields


@pytest.fixture(scope="module")
def spark():
    """Inicializa uma sessão Spark isolada para testes de qualidade."""

    os.environ["PYSPARK_PYTHON"] = sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

    from pyspark.sql import SparkSession

    print("\nInicializando SparkSession...")

    session = (
        SparkSession.builder.master("local[1]")
        .appName("Silver Quality Tests")
        .config("spark.ui.enabled", "false")
        .config("spark.sql.shuffle.partitions", "1")
        .config("spark.default.parallelism", "1")
        .config("spark.pyspark.python", sys.executable)
        .config("spark.pyspark.driver.python", sys.executable)
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .config("spark.sql.ansi.enabled", "true")
        .getOrCreate()
    )

    session.sparkContext.setLogLevel("ERROR")

    print("SparkSession inicializada.")

    try:
        yield session
    finally:
        print("Encerrando SparkSession...")
        session.stop()


def test_passenger_conversion(spark):
    """Valida a conversão segura da quantidade de passageiros."""

    print("\nCriando DataFrame de passageiros...")

    df = spark.sql("""
        SELECT *
        FROM VALUES
            (0, '2.0'),
            (1, '2.5'),
            (2, '2147483648'),
            (3, CAST(NULL AS STRING))
        AS passengers(id, passenger_count)
    """)

    contract = {
        "fields": [
            {"name": "passenger_count", "type": "integer"},
        ]
    }

    print("Aplicando conversões...")

    converted = convert_fields(df, contract)

    print("Coletando resultados...")

    rows = converted.orderBy("id").collect()

    print("Validando resultados...")

    assert [(r.passenger_count, r._invalid_passenger_count) for r in rows] == [
        (2, False),
        (None, True),
        (None, True),
        (None, False),
    ]


def test_money_conversion(spark):
    """Valida a conversão segura dos valores monetários."""

    df = spark.sql("""
        SELECT
            id,
            CAST(amount AS DOUBLE) AS total_amount
        FROM VALUES
            (0, 1.25),
            (1, 1.234),
            (2, -2.5),
            (3, NULL)
        AS amounts(id, amount)
    """)

    contract = {
        "fields": [
            {"name": "total_amount", "type": "decimal(18,2)"},
        ]
    }

    rows = convert_fields(df, contract).orderBy("id").collect()

    assert [r._invalid_total_amount for r in rows] == [
        False,
        True,
        False,
        False,
    ]
