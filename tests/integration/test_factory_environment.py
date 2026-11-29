"""Integration tests for the Spark Session Factory."""

import platform
import sys

import pytest

from src.utils.spark_session import get_spark_session

pytestmark = pytest.mark.integration


def test_session_reuse(spark):
    another_session = get_spark_session()

    assert another_session is spark


def test_delta_extension(spark):
    extensions = spark.conf.get("spark.sql.extensions")

    assert "io.delta.sql.DeltaSparkSessionExtension" in extensions


def test_delta_catalog(spark):
    catalog = spark.conf.get("spark.sql.catalog.spark_catalog")

    assert catalog == ("org.apache.spark.sql.delta.catalog.DeltaCatalog")


def test_python_configuration(spark):
    assert spark.sparkContext.pythonExec == sys.executable


@pytest.mark.skipif(
    platform.system() != "Windows",
    reason="Hadoop Windows native libraries validation",
)
def test_hadoop_native_io(spark):
    jvm = spark._jvm

    assert jvm.org.apache.hadoop.util.NativeCodeLoader.isNativeCodeLoaded()

    assert jvm.org.apache.hadoop.io.nativeio.NativeIO.isAvailable()
