"""Shared fixtures for the iFood Lakehouse test suite."""

import logging

import pytest

from src.utils.spark_session import get_spark_session

LOGGER = logging.getLogger(__name__)


@pytest.fixture(scope="session")
def spark():
    """Provide a shared SparkSession for integration tests."""

    LOGGER.info("Initializing Spark test session")

    session = get_spark_session(app_name="iFood Integration Tests")

    session.sparkContext.setLogLevel("ERROR")

    try:
        yield session

    finally:
        LOGGER.info("Stopping Spark test session")
        session.stop()


@pytest.fixture
def sample_trips(spark):
    """Provide synthetic taxi trip records."""

    schema = """
        trip_id INT,
        VendorID INT,
        passenger_count INT,
        total_amount DOUBLE
    """

    data = [
        (1, 1, 2, 25.50),
        (2, 2, 1, 15.00),
        (3, 1, 3, 42.00),
        (4, 2, 2, 30.00),
        (5, 1, 1, 18.50),
    ]

    return spark.createDataFrame(data, schema)


@pytest.fixture
def delta_path(tmp_path):
    """Provide an isolated Delta table location."""

    return (tmp_path / "delta_table").as_uri()
