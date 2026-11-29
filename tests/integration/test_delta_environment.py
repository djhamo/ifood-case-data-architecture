import pytest
from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession


@pytest.mark.integration
def test_delta_write_and_read(tmp_path):
    builder = (
        SparkSession.builder.master("local[2]")
        .appName("Delta Environment Test")
        .config("spark.ui.enabled", "false")
        .config("spark.sql.shuffle.partitions", "2")
        .config(
            "spark.sql.extensions",
            "io.delta.sql.DeltaSparkSessionExtension",
        )
        .config(
            "spark.sql.catalog.spark_catalog",
            "org.apache.spark.sql.delta.catalog.DeltaCatalog",
        )
    )

    spark = configure_spark_with_delta_pip(builder).getOrCreate()

    try:
        path = str(tmp_path / "delta_test")

        spark.range(10).write.format("delta").mode("overwrite").save(path)

        result = spark.read.format("delta").load(path)

        assert result.count() == 10
    finally:
        spark.stop()
