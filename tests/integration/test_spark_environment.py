
import pytest
from pyspark.sql import SparkSession


@pytest.fixture(scope="module")
def spark():
    session = (
        SparkSession.builder
        .master("local[2]")
        .appName("iFood Environment Test")
        .config("spark.ui.enabled", "false")
        .config("spark.sql.shuffle.partitions", "2")
        .getOrCreate()
    )

    yield session

    session.stop()


@pytest.mark.integration
def test_spark_session(spark):
    assert spark.range(10).count() == 10


@pytest.mark.integration
def test_spark_sql(spark):
    result = spark.sql(
        "SELECT 10 + 20 AS result"
    ).first()

    assert result["result"] == 30
