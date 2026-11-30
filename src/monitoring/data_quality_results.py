"""Métricas por regra e execução."""


def write_metrics(df, table, run_id, month, total, contract):
    """Registra inclusive regras sem ocorrências."""
    from pyspark.sql import functions as F

    codes = [f"DQ-{i:03d}" for i in range(3, 17)] + [
        f"TYPE-{f['name']}" for f in contract["fields"]
    ]
    counts = {
        r.rule_id: r["count"]
        for r in df.select(F.explode("_quality_flags").alias("rule_id"))
        .groupBy("rule_id")
        .count()
        .collect()
    }
    rows = [(run_id, month, code, total, counts.get(code, 0)) for code in codes]
    metrics = df.sparkSession.createDataFrame(
        rows,
        (
            "run_id string, "
            "source_month string, "
            "rule_id string, "
            "records_evaluated long, "
            "records_affected long"
        ),
    )
    (
        metrics.withColumn("source_month", F.col("source_month").cast("date"))
        .withColumn(
            "violation_rate",
            F.when(
                F.col("records_evaluated") > 0,
                F.col("records_affected") / F.col("records_evaluated"),
            ),
        )
        .withColumn("evaluated_at", F.current_timestamp())
        .write.format("delta")
        .mode("append")
        .saveAsTable(table)
    )
