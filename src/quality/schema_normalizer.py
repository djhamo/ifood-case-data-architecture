"""Política estrutural explícita, sem dependência de Spark para revisão."""


def canonical_type(value: str) -> str:
    """Normaliza a representação textual de tipos."""
    value = value.lower().replace(" ", "")
    return {"integer": "int", "long": "bigint"}.get(value, value)


def validate_policy(contract: dict) -> None:
    """Rejeita aliases ambíguos e políticas sem destino definido."""
    names = {field["name"] for field in contract["fields"]}
    seen = set(names)
    for target, aliases in contract.get("column_aliases", {}).items():
        if target not in names or not isinstance(aliases, list):
            raise ValueError("Política de aliases inválida.")
        for alias in aliases:
            if not isinstance(alias, str) or not alias.strip() or alias in seen:
                raise ValueError("Alias inválido ou ambíguo.")
            seen.add(alias)
    types = {canonical_type(field["type"]) for field in contract["fields"]}
    for target, sources in contract.get("type_compatibility", {}).items():
        if canonical_type(target) not in types or not isinstance(sources, list):
            raise ValueError("Política de tipos inválida.")
        if any(not isinstance(source, str) or not source.strip() for source in sources):
            raise ValueError("Tipo de origem inválido.")


def review_schema(fields: list[dict], contract: dict) -> dict:
    """Classifica aliases, conversões candidatas e divergências impeditivas."""
    validate_policy(contract)
    expected = {field["name"]: field for field in contract["fields"]}
    aliases = {
        alias: name
        for name, values in contract.get("column_aliases", {}).items()
        for alias in values
    }
    allowed = {
        canonical_type(k): {canonical_type(v) for v in values}
        for k, values in contract.get("type_compatibility", {}).items()
    }
    actual, renames, collisions, conversions, incompatible = {}, {}, [], [], []
    for field in fields:
        original = field["name"]
        name = aliases.get(original, original)
        if name in actual:
            collisions.append(name)
        actual[name] = canonical_type(field["type"])
        if original != name:
            renames[original] = name
    for name in sorted(actual.keys() & expected.keys()):
        target = canonical_type(expected[name]["type"])
        source = actual[name]
        if source != target:
            entry = {"name": name, "source": source, "target": target}
            (conversions if source in allowed.get(target, set()) else incompatible).append(entry)
    return {
        "missing": sorted(n for n, f in expected.items() if f["required"] and n not in actual),
        "unexpected": sorted(actual.keys() - expected.keys()),
        "collisions": sorted(set(collisions)),
        "aliases": renames,
        "conversions": conversions,
        "incompatible": incompatible,
    }


def normalize_columns(dataframe, contract: dict):
    """Normaliza nomes somente; não converte valores nem altera tipos."""
    fields = [{"name": f.name, "type": f.dataType.simpleString()} for f in dataframe.schema]
    review = review_schema(fields, contract)
    if any(review[k] for k in ("missing", "unexpected", "collisions", "incompatible")):
        raise ValueError(f"Schema de origem bloqueado: {review}")
    return dataframe.toDF(*(review["aliases"].get(n, n) for n in dataframe.columns))
