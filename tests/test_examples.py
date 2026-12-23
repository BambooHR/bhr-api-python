"""Static checks that ``examples/`` only uses SDK names that exist.

Spec updates rename generated methods, and nothing executes the examples, so
they went stale unnoticed. This parses each example and checks its SDK imports
and ``client.<accessor>().<method>(...)`` calls. No example code is run and no
HTTP requests are made.
"""

from __future__ import annotations

import ast
import importlib
import inspect
from pathlib import Path

import pytest

import bamboohr_sdk.api
from bamboohr_sdk.client import BambooHRClient

EXAMPLES = sorted((Path(__file__).resolve().parent.parent / "examples").glob("*.py"))


def _accessor_classes() -> dict[str, type]:
    """Map accessor names (``employees``) to API classes (``EmployeesApi``)."""
    classes: dict[str, type] = {}
    for name, function in inspect.getmembers(BambooHRClient, inspect.isfunction):
        returns = function.__annotations__.get("return")
        if isinstance(returns, str) and hasattr(bamboohr_sdk.api, returns):
            classes[name] = getattr(bamboohr_sdk.api, returns)
    return classes


ACCESSORS = _accessor_classes()


def _is_client(node: ast.expr) -> bool:
    """Whether ``node`` is a variable or attribute named like a client."""
    name = node.id if isinstance(node, ast.Name) else node.attr if isinstance(node, ast.Attribute) else ""
    return name.endswith("client")


def _import_problems(node: ast.ImportFrom) -> list[str]:
    if node.module is None or not node.module.startswith("bamboohr_sdk"):
        return []
    module = importlib.import_module(node.module)
    return [
        f"line {node.lineno}: {node.module} has no {alias.name}"
        for alias in node.names
        if not hasattr(module, alias.name)
    ]


def _call_problems(node: ast.Call) -> list[str]:
    function = node.func
    if not (isinstance(function, ast.Attribute) and isinstance(function.value, ast.Call)):
        return []
    accessor = function.value.func
    if not (isinstance(accessor, ast.Attribute) and _is_client(accessor.value)):
        return []
    where = f"line {node.lineno}: {accessor.attr}().{function.attr}"
    if accessor.attr not in ACCESSORS:
        return [] if hasattr(BambooHRClient, accessor.attr) else [f"{where}: no such accessor"]
    method = getattr(ACCESSORS[accessor.attr], function.attr, None)
    if method is None:
        return [f"{where}: no such method"]
    keywords = {keyword.arg: None for keyword in node.keywords if keyword.arg}
    try:
        inspect.signature(method).bind(None, *node.args, **keywords)
    except TypeError as typeError:
        return [f"{where}: {typeError}"]
    return []


def _problems(source: str) -> list[str]:
    problems: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.ImportFrom):
            problems += _import_problems(node)
        elif isinstance(node, ast.Call):
            problems += _call_problems(node)
    return problems


@pytest.mark.parametrize("path", EXAMPLES, ids=lambda path: path.name)
def test_example_uses_existing_sdk_names(path: Path) -> None:
    assert _problems(path.read_text(encoding="utf-8")) == []


@pytest.mark.parametrize(
    "source",
    [
        "from bamboohr_sdk.exceptions import NopeException",
        "client.nope().list_employees()",
        "self._client.employees().nope()",
        "client.employees().get_employee(nope='1')",
        "client.employees().get_employee()",
    ],
)
def test_checker_detects_stale_usage(source: str) -> None:
    assert len(_problems(source)) == 1
