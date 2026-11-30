"""Classificação e elegibilidade independentes."""

from src.quality.rules import REJECTION_CODES, conditions
from src.quality.type_converter import convert_fields


def classify(df, contract, run_id):
    """Classifica cada registro uma única vez e preserva duplicidades."""
    from pyspark.sql import Window
    from pyspark.sql import functions as F

    df = convert_fields(df, contract)
    df = df.withColumn("_duplicate_count", F.count("*").over(Window.partitionBy("_record_hash")))
    rules = conditions()
    for field in contract["fields"]:
        name = field["name"]
        rules[f"TYPE-{name}"] = F.col(f"_invalid_{name}")
    flags = F.array(*[F.when(condition, F.lit(code)) for code, condition in rules.items()])
    df = df.withColumn("_quality_flags", F.filter(flags, lambda x: x.isNotNull()))
    rejected = F.exists(F.col("_quality_flags"), lambda x: x.isin(*REJECTION_CODES))
    df = df.withColumn(
        "_quality_status",
        F.when(rejected, "REJECTED")
        .when(F.size("_quality_flags") > 0, "WARNING")
        .otherwise("VALID"),
    )
    p = F.col("tpep_pickup_datetime")
    return (
        df.withColumn("pickup_date", p.cast("date"))
        .withColumn("pickup_hour", F.hour(p))
        .withColumn("reference_month", F.trunc("pickup_date", "month"))
        .withColumn(
            "trip_duration_seconds",
            F.expr("timestampdiff(SECOND, tpep_pickup_datetime, tpep_dropoff_datetime)"),
        )
        .withColumn("_is_revenue_eligible", ~rejected & F.col("total_amount").isNotNull())
        .withColumn(
            "_is_passenger_eligible",
            ~rejected & F.coalesce(F.col("passenger_count") >= 0, F.lit(False)),
        )
        .withColumn("_processed_at", F.current_timestamp())
        .withColumn("_validation_run_id", F.lit(run_id))
        .drop("_duplicate_count", *[f"_invalid_{f['name']}" for f in contract["fields"]])
    )
