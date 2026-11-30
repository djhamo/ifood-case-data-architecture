"""Testes da política de evolução estrutural."""

import pytest

from src.quality.schema_normalizer import review_schema, validate_policy

CONTRACT = {
    "fields": [{"name": "airport_fee", "type": "decimal(18,2)", "required": True}],
    "column_aliases": {"airport_fee": ["Airport_fee"]},
    "type_compatibility": {"decimal(18,2)": ["double"]},
}


def test_known_alias():
    result = review_schema([{"name": "Airport_fee", "type": "double"}], CONTRACT)
    assert result["aliases"] == {"Airport_fee": "airport_fee"}
    assert not result["missing"] and not result["unexpected"]
    assert len(result["conversions"]) == 1


def test_collision():
    result = review_schema(
        [{"name": n, "type": "double"} for n in ("airport_fee", "Airport_fee")], CONTRACT
    )
    assert result["collisions"] == ["airport_fee"]


def test_unknown_alias():
    result = review_schema([{"name": "AIRPORT_FEE", "type": "double"}], CONTRACT)
    assert result["missing"] == ["airport_fee"]
    assert result["unexpected"] == ["AIRPORT_FEE"]


def test_incompatible():
    result = review_schema([{"name": "airport_fee", "type": "string"}], CONTRACT)
    assert len(result["incompatible"]) == 1


def test_invalid_policy():
    with pytest.raises(ValueError):
        validate_policy({**CONTRACT, "column_aliases": {"unknown": ["x"]}})
