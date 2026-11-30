"""Testes de integração do contexto de execução."""

import pytest

from src.core.bootstrap import bootstrap

pytestmark = pytest.mark.integration


def test_bootstrap_spark_environment(spark):
    """Valida a integração do Bootstrap com a Factory."""

    ctx = bootstrap(
        app_name="iFood - Teste de Integração",
        enable_spark=True,
    )

    assert ctx.spark is spark
    assert ctx.spark.range(10).count() == 10


def test_bootstrap_data_contract():
    """Valida o acesso ao contrato instalado."""

    ctx = bootstrap()

    contract = ctx.load_contract()

    assert contract["dataset"]["name"] == "yellow_taxi_trips"
