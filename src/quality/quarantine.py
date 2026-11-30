"""Separação exclusiva dos registros classificados."""

from src.quality.rules import REJECTION_CODES


def split_records(df):
    """Retorna registros aceitos e rejeitados com evidências de origem."""
    from pyspark.sql import functions as F

    accepted = df.where(F.col("_quality_status") != "REJECTED")
    rejected = (
        df.where(F.col("_quality_status") == "REJECTED")
        .withColumn(
            "_rejection_codes", F.filter("_quality_flags", lambda x: x.isin(*REJECTION_CODES))
        )
        .withColumn("_rejected_at", F.current_timestamp())
    )
    return accepted, rejected
