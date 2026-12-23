"""Tests for scripts/normalize_spec.py.

These cover which unions are collapsed and, just as importantly, which are left
alone: rewriting too much would silently change the generated types.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT_PATH = Path(__file__).resolve().parent.parent / "scripts" / "normalize_spec.py"


def _load_module():
    """Import normalize_spec.py by path (scripts/ is not an importable package)."""
    spec = importlib.util.spec_from_file_location("normalize_spec", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


normalize_spec = _load_module()

NULL = {"type": "null"}


@pytest.mark.parametrize("keyword", ["oneOf", "anyOf"])
@pytest.mark.parametrize("null_first", [True, False])
def test_collapses_nullable_union(keyword: str, null_first: bool) -> None:
    member = {"type": "string", "format": "date"}
    members = [NULL, member] if null_first else [member, NULL]

    result, count = normalize_spec.normalize({keyword: members})

    assert result == {"type": ["string", "null"], "format": "date"}
    assert count == 1


def test_outer_description_wins() -> None:
    schema = {"description": "outer", "oneOf": [{"type": "string", "description": "inner"}, NULL]}

    result, _ = normalize_spec.normalize(schema)

    assert result == {"description": "outer", "type": ["string", "null"]}


def test_collapses_nested_unions() -> None:
    inner = {"oneOf": [{"type": "integer"}, NULL]}
    schema = {"oneOf": [{"type": "object", "properties": {"id": inner}}, NULL]}

    result, count = normalize_spec.normalize(schema)

    assert result == {"type": ["object", "null"], "properties": {"id": {"type": ["integer", "null"]}}}
    assert count == 2


@pytest.mark.parametrize(
    "schema",
    [
        {"oneOf": [{"$ref": "#/components/schemas/A"}, NULL]},
        {"oneOf": [{"type": "integer"}, {"type": "string"}, NULL]},
        {"oneOf": [{"type": "integer"}, {"type": "string"}]},
        {"anyOf": [NULL, NULL]},
    ],
)
def test_leaves_other_unions_alone(schema: dict) -> None:
    assert normalize_spec.normalize(schema) == (schema, 0)


def test_union_valued_records_in_arrays_become_free_form() -> None:
    values = {"anyOf": [{"type": "string"}, {"type": "integer"}, NULL]}
    record = {"type": "object", "additionalProperties": values}
    spec = {"rows": {"type": "array", "items": record}, "map": {"type": "object", "additionalProperties": values}}

    normalize_spec.fix_shapes(spec)

    assert spec["rows"]["items"]["additionalProperties"] is True
    assert spec["map"]["additionalProperties"] == values


def test_required_nullable_object_becomes_optional() -> None:
    link = {"type": ["object", "null"], "properties": {"href": {"type": "string"}}}
    spec = {"required": ["prev", "name"], "properties": {"prev": link, "name": {"type": ["string", "null"]}}}

    normalize_spec.fix_shapes(spec)

    assert spec["required"] == ["name"]


def test_required_nullable_property_behind_all_of_becomes_optional() -> None:
    base = {
        "required": ["id", "name"],
        "properties": {"id": {"type": "string"}, "name": {"type": ["string", "null"]}},
    }
    spec = {"schemas": {"Base": base, "Child": {"allOf": [{"$ref": "#/schemas/Base"}]}}}

    normalize_spec.fix_shapes(spec)

    assert base["required"] == ["id"]


def test_main_reads_yaml_and_keeps_dates_as_strings(tmp_path: Path) -> None:
    source = tmp_path / "spec.yaml"
    output = tmp_path / "out" / "spec.json"
    source.write_text("a: { example: 2026-01-31, oneOf: [{ type: string }, { type: 'null' }] }\n")

    assert normalize_spec.main(["normalize_spec.py", str(source), str(output)]) == 0

    assert json.loads(output.read_text()) == {"a": {"example": "2026-01-31", "type": ["string", "null"]}}


def test_missing_security_is_added_only_where_a_401_is_documented() -> None:
    spec = {
        "components": {"securitySchemes": {"oauth": {}, "basic": {}, "session": {}}},
        "paths": {
            "/timezones": {"get": {"security": [], "responses": {"200": {}, "401": {}}}},
            "/employees": {"get": {"security": [{"basic": []}, {"oauth": []}], "responses": {"200": {}}}},
            "/login": {"post": {"security": [], "responses": {"200": {}, "403": {}}}},
        },
    }

    normalize_spec.fix_security(spec)

    assert spec["paths"]["/timezones"]["get"]["security"] == [{"basic": []}, {"oauth": []}]
    assert spec["paths"]["/login"]["post"]["security"] == []
