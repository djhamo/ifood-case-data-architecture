import pytest

from src.utils.spark_session import get_spark_session


@pytest.fixture(scope="module")
def spark():
    session = get_spark_session("iFood integration tests")
    yield session
    session.stop()


@pytest.mark.integration
def test_worker(spark):
    assert spark.sparkContext.parallelize([1, 2]).map(lambda x: x * 2).collect() == [2, 4]


@pytest.mark.integration
def test_delta(spark, tmp_path):
    from delta.tables import DeltaTable

    path = (tmp_path / "delta").as_uri()
    spark.createDataFrame([(1, 10), (2, 20)], "id INT, amount INT").write.format("delta").save(path)
    table = DeltaTable.forPath(spark, path)
    updates = spark.createDataFrame([(2, 25), (3, 30)], "id INT, amount INT")
    for _ in range(2):
        (table.alias("t").merge(updates.alias("s"), "t.id = s.id")
         .whenMatchedUpdateAll().whenNotMatchedInsertAll().execute())
    assert [(r.id, r.amount) for r in table.toDF().orderBy("id").collect()] == [(1, 10), (2, 25), (3, 30)]
    assert spark.read.format("delta").option("versionAsOf", 0).load(path).count() == 2
    assert table.history().count() >= 2
