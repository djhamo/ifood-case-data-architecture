"""Conversões explícitas da Bronze para o contrato Silver."""


def convert_fields(df, contract):
    """Preserva os valores originais em JSON e sinaliza conversões inválidas."""
    from pyspark.sql import functions as F

    fields = contract["fields"]
    df = df.withColumn(
        "_raw_values",
        F.to_json(F.struct(*[F.col(f["name"]) for f in fields]), {"ignoreNullFields": "false"}),
    )
    for field in fields:
        name, kind = field["name"], field["type"]
        raw = F.col(name)
        if kind == "integer":
            # BIGINT ou texto numérico produzido pelo Spark na Bronze.
            numeric = F.expr(f"try_cast(`{name}` as double)")
            candidate = (
                F.expr(f"try_cast(`{name}` as int)")
                if name not in {"RatecodeID", "passenger_count"}
                else numeric.cast("int")
            )
            valid = numeric.between(-2147483648, 2147483647) & (
                numeric == F.floor(F.when(numeric.between(-2147483648, 2147483647), numeric))
            )
            # O cast ANSI só é avaliado dentro do ramo válido.
            value = F.when(valid, candidate)
        elif kind == "decimal(18,2)":
            candidate = F.expr(f"try_cast(`{name}` as decimal(18,2))")
            # Aceita apenas valores que retornam ao DOUBLE original.
            value = F.when(candidate.cast("double") == raw, candidate)
        elif kind == "double":
            value = F.when(~F.isnan(raw) & (F.abs(raw) != float("inf")), raw)
        else:
            value = raw
        df = df.withColumn(f"_invalid_{name}", raw.isNotNull() & value.isNull()).withColumn(
            name, value
        )
    return df
