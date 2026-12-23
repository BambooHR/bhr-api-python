"""The version in ``pyproject.toml`` must match the version compiled into the generated code."""

from __future__ import annotations

import re
from pathlib import Path

import bamboohr_sdk
from bamboohr_sdk.configuration import _SDK_USER_AGENT

PYPROJECT = Path(__file__).resolve().parent.parent / "pyproject.toml"


def test_generated_code_reports_the_package_version() -> None:
    match = re.search(r'^version = "(.+)"$', PYPROJECT.read_text(encoding="utf-8"), re.MULTILINE)
    assert match is not None

    # On failure after a version bump: run `make generate`
    assert bamboohr_sdk.__version__ == match.group(1)
    assert f"BHR-SDK/{match.group(1)}/Python" == _SDK_USER_AGENT
