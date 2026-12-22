#!/usr/bin/env python3
"""Rewrite parts of the OpenAPI spec that the generator turns into broken code.

**Nullable unions.** The upstream spec writes nullable fields as a union with a ``null`` member::

    oneOf: [{type: string}, {type: 'null'}]

openapi-generator turns many of those into one wrapper model per field that
references an undefined ``none_type``, which makes the whole package
unimportable. The equivalent OpenAPI 3.1 spelling generates a plain
``StrictStr | None``::

    type: [string, 'null']

Unions with a ``$ref`` or
with several non-null members are left alone; ``post_generate.py`` fixes the few
of those that still come out referencing ``none_type``.

**Free-form records in arrays.** Array items that are pure maps with a union
value type (e.g. employee directory rows) generate ``dict[...].from_dict(...)``,
which raises on every response. They become ``dict[str, Any]`` instead.

**Required but nullable properties.** The generator drops the nullability of
required objects and of required properties inherited through ``allOf``, so a
``null`` (e.g. the ``prev`` link of a first page) raises. They become optional.

**Missing security.** An operation that declares ``security: []`` but documents a
401 does need credentials. It gets the schemes most operations use; otherwise the SDK sends none.
Operations without a 401 (e.g. login) stay unauthenticated.

This runs on a scratch copy before generation, so ``specs/public.yaml`` stays
byte-identical to the published (checksummed) spec.

Usage:
    python scripts/normalize_spec.py INPUT OUTPUT.json
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

NULL_SCHEMA = {"type": "null"}


class _SpecLoader(yaml.SafeLoader):
    """SafeLoader that keeps date-like scalars as strings, so they survive JSON output."""


_SpecLoader.yaml_implicit_resolvers = {
    char: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for char, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def _collapse_union(schema: dict[str, Any]) -> dict[str, Any] | None:
    """Return ``schema`` with its nullable union collapsed, or None if it has none."""
    if "type" in schema:
        return None
    for keyword in ("oneOf", "anyOf"):
        members = schema.get(keyword)
        if not isinstance(members, list) or len(members) != 2 or NULL_SCHEMA not in members:
            continue
        member = members[0] if members[1] == NULL_SCHEMA else members[1]
        if not isinstance(member.get("type"), str) or member == NULL_SCHEMA:
            continue
        outer = {key: value for key, value in schema.items() if key != keyword}
        # The field's own description/example wins over the union member's.
        return {**member, **outer, "type": [member["type"], "null"]}
    return None


def normalize(node: Any) -> tuple[Any, int]:
    """Collapse every two-member nullable union in ``node``.

    :param node: Parsed OpenAPI document, or any part of one.
    :return: The rewritten node and the number of unions collapsed.
    """
    count = 0
    if isinstance(node, dict):
        collapsed = _collapse_union(node)
        if collapsed is not None:
            node = collapsed
            count = 1
        items = {key: normalize(value) for key, value in node.items()}
        return {key: value for key, (value, _) in items.items()}, count + sum(n for _, n in items.values())
    if isinstance(node, list):
        results = [normalize(item) for item in node]
        return [value for value, _ in results], sum(n for _, n in results)
    return node, count


def _is_nullable(schema: Any) -> bool:
    return isinstance(schema, dict) and isinstance(schema.get("type"), list) and "null" in schema["type"]


def _resolve(spec: dict[str, Any], schema: Any) -> Any:
    """Follow a local ``$ref``, returning ``schema`` itself if it has none."""
    while isinstance(schema, dict) and "$ref" in schema:
        target: Any = spec
        for part in schema["$ref"].removeprefix("#/").split("/"):
            target = target[part.replace("~1", "/").replace("~0", "~")]
        schema = target
    return schema


def _relax_required(schema: dict[str, Any], *, objects_only: bool) -> None:
    """Drop nullable properties from ``required``, in place."""
    properties = schema.get("properties")
    required = schema.get("required")
    if not isinstance(properties, dict) or not isinstance(required, list):
        return
    kept = [
        name
        for name in required
        if not _is_nullable(properties.get(name)) or (objects_only and "object" not in properties[name]["type"])
    ]
    if kept:
        schema["required"] = kept
    else:
        del schema["required"]


def fix_shapes(spec: dict[str, Any]) -> None:
    """Apply the array-record and required-nullable rewrites to ``spec`` in place.

    :param spec: Document already processed by :func:`normalize`.
    """
    pending: list[Any] = [spec]
    while pending:
        node = pending.pop()
        if isinstance(node, list):
            pending.extend(node)
            continue
        if not isinstance(node, dict):
            continue

        items = node.get("items")
        if isinstance(items, dict) and "properties" not in items and "title" not in items:
            values = items.get("additionalProperties")
            if isinstance(values, dict) and ("oneOf" in values or "anyOf" in values):
                items["additionalProperties"] = True

        _relax_required(node, objects_only=True)
        if isinstance(node.get("allOf"), list):
            for member in node["allOf"]:
                _relax_required(_resolve(spec, member), objects_only=False)

        pending.extend(node.values())


def fix_security(spec: dict[str, Any]) -> None:
    """Declare credentials for operations that document a 401 but no security, in place.

    :param spec: Parsed OpenAPI document.
    """
    operations = [
        operation
        for path_item in spec.get("paths", {}).values()
        for operation in path_item.values()
        if isinstance(operation, dict)
    ]
    schemes = Counter(
        tuple(sorted({name for requirement in operation["security"] for name in requirement}))
        for operation in operations
        if operation.get("security")
    )
    if not schemes:
        return
    usual = schemes.most_common(1)[0][0]
    for operation in operations:
        if operation.get("security") == [] and "401" in operation["responses"]:
            operation["security"] = [{name: []} for name in usual]


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("Usage: normalize_spec.py INPUT OUTPUT.json", file=sys.stderr)
        return 1
    source, output = Path(argv[1]), Path(argv[2])
    spec, count = normalize(yaml.load(source.read_text(encoding="utf-8"), Loader=_SpecLoader))
    fix_shapes(spec)
    fix_security(spec)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"normalize_spec: collapsed {count} nullable union(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
