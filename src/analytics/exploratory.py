"""Agregações exploratórias distribuídas, sem alterar as tabelas de origem."""

from src.pipelines.gold import event_bounds


def event_scope(fact, contract):
    """Restringe a análise ao período de eventos do contrato."""
    from pyspark.sql import functions as F

    start, end = event_bounds(contract)
    return fact.where((F.col("pickup_date") >= start) & (F.col("pickup_date") < end))


def quality_summary(bronze, fact, quarantine):
    """Reconcilia volumes por competência de origem, sem filtro de evento."""
    from pyspark.sql import functions as F

    b = bronze.groupBy("_source_month").agg(F.count("*").alias("bronze_records"))
    g = fact.groupBy("_source_month").agg(
        F.count("*").alias("gold_records"),
        F.count(F.when(F.col("_quality_status") == "VALID", 1)).alias("valid_records"),
        F.count(F.when(F.col("_quality_status") == "WARNING", 1)).alias("warning_records"),
    )
    q = quarantine.groupBy("_source_month").agg(F.count("*").alias("rejected_records"))
    return (
        b.join(g, "_source_month", "full")
        .join(q, "_source_month", "full")
        .fillna(0)
        .withColumn(
            "difference",
            F.col("bronze_records") - F.col("gold_records") - F.col("rejected_records"),
        )
        .withColumn(
            "rejection_rate",
            F.when(
                F.col("bronze_records") > 0, F.col("rejected_records") / F.col("bronze_records")
            ),
        )
        .orderBy("_source_month")
    )


def measures(df):
    """Aplica elegibilidade por indicador, sem remover linhas da população."""
    from pyspark.sql import functions as F

    return df.select(
        "*",
        F.when(F.col("_is_revenue_eligible"), F.col("total_amount")).alias("amount"),
        F.when(F.col("_is_passenger_eligible"), F.col("passenger_count")).alias("passengers"),
        F.when(F.col("trip_distance") >= 0, F.col("trip_distance")).alias("distance"),
        F.when(F.col("trip_duration_seconds") >= 0, F.col("trip_duration_seconds") / 60.0).alias(
            "duration_minutes"
        ),
    )


def grouped_metrics(df, *keys):
    """Calcula volumes e denominadores explícitos por grupo."""
    from pyspark.sql import functions as F

    return (
        df.groupBy(*keys)
        .agg(
            F.count("*").alias("trips"),
            F.count("amount").alias("revenue_eligible_trips"),
            F.sum("amount").alias("total_amount"),
            F.avg("amount").alias("avg_amount"),
            F.count("passengers").alias("passenger_eligible_trips"),
            F.sum("passengers").alias("total_passengers"),
            F.avg("passengers").alias("avg_passengers"),
        )
        .orderBy(*keys)
    )


METRICS = ("amount", "passengers", "distance", "duration_minutes")


def descriptive(df):
    """Calcula estatísticas e quantis aproximados para cada população elegível."""
    from pyspark.sql import functions as F

    expressions = []
    for name in METRICS:
        expressions.extend(
            [
                F.count(name).alias(f"{name}_count"),
                F.min(name).alias(f"{name}_min"),
                F.max(name).alias(f"{name}_max"),
                F.avg(name).alias(f"{name}_mean"),
                F.stddev_samp(name).alias(f"{name}_stddev"),
                F.percentile_approx(name, [0.01, 0.25, 0.5, 0.75, 0.99], 10000).alias(
                    f"{name}_quantiles"
                ),
            ]
        )
    return df.agg(*expressions)


def outlier_summary(df, statistics):
    """Conta extremos IQR sem excluir registros; limites aproximados."""
    from pyspark.sql import functions as F

    expressions = []
    for name in METRICS:
        quantiles = statistics[f"{name}_quantiles"]
        if quantiles is None:
            expressions.append(F.lit(None).cast("long").alias(f"{name}_outliers"))
            continue
        q1, q3 = quantiles[1], quantiles[3]
        spread = q3 - q1
        low, high = float(q1) - 1.5 * float(spread), float(q3) + 1.5 * float(spread)
        expressions.append(
            F.count(F.when((F.col(name) < low) | (F.col(name) > high), 1)).alias(f"{name}_outliers")
        )
    return df.agg(*expressions)


def correlations(df):
    """Calcula Pearson e quantidade de pares não nulos por combinação."""
    from itertools import combinations

    from pyspark.sql import functions as F

    expressions = []
    for left, right in combinations(METRICS, 2):
        key = f"{left}_{right}"
        expressions.extend(
            [
                F.corr(left, right).alias(key),
                F.count(F.when(F.col(left).isNotNull() & F.col(right).isNotNull(), 1)).alias(
                    f"{key}_pairs"
                ),
            ]
        )
    return df.agg(*expressions)


def anomaly_summary(df):
    """Quantifica sinais de qualidade antes dos filtros de elegibilidade."""
    from pyspark.sql import functions as F

    return df.agg(
        F.count("*").alias("trips"),
        F.count(F.when(F.col("total_amount") < 0, 1)).alias("negative_amounts"),
        F.count(F.when(F.col("passenger_count") == 0, 1)).alias("zero_passengers"),
        F.count(F.when(F.col("trip_distance") < 0, 1)).alias("negative_distances"),
        F.count(F.when(F.col("trip_duration_seconds") == 0, 1)).alias("zero_duration"),
        F.count(F.when(F.col("_source_month") != F.col("reference_month"), 1)).alias(
            "source_event_mismatch"
        ),
    )
