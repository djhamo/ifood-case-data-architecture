"""Regras de qualidade por registro, sem descarte implícito."""

REJECTION_CODES = ("DQ-003", "DQ-004", "DQ-005")


def conditions():
    """Retorna expressões Spark para as regras de qualidade."""
    from pyspark.sql import functions as F

    p, d = F.col("tpep_pickup_datetime"), F.col("tpep_dropoff_datetime")
    n, amount, distance = F.col("passenger_count"), F.col("total_amount"), F.col("trip_distance")
    return {
        "DQ-003": p.isNull(),
        "DQ-004": d.isNull(),
        "DQ-005": d < p,
        "DQ-006": n.isNull() & ~F.col("_invalid_passenger_count"),
        "DQ-007": n < 0,
        "DQ-008": n == 0,
        "DQ-009": amount.isNull(),
        "DQ-010": amount < 0,
        "DQ-011": distance < 0,
        "DQ-012": distance == 0,
        "DQ-013": F.trunc(p.cast("date"), "month") != F.col("_source_month"),
        "DQ-014": F.col("_duplicate_count") > 1,
        "DQ-015": F.col("VendorID").isNull() | ~F.col("VendorID").isin(1, 2),
        "DQ-016": p == d,
    }
