from src.pipelines.bronze import bronze_type


def test_mixed_types():
    assert bronze_type("RatecodeID", "integer") == "string"
    assert bronze_type("passenger_count", "integer") == "string"


def test_integer_widening():
    assert bronze_type("VendorID", "integer") == "bigint"


def test_money_preserved():
    assert bronze_type("total_amount", "decimal(18,2)") == "double"


def test_timestamp_preserved():
    assert bronze_type("tpep_pickup_datetime", "timestamp_ntz") == "timestamp_ntz"
