"""Tests for the BambooHR-specific behavior in ``templates-python/api_client.mustache``.

The response bodies mirror what the live API returns where it differs from the spec.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any
from unittest.mock import patch

import pytest
from pydantic import ValidationError

from bamboohr_sdk.api_client import ApiClient
from bamboohr_sdk.client import BambooHRClient
from bamboohr_sdk.configuration import Configuration


def _deserialize(data: Any, response_type: str) -> Any:
    return ApiClient(Configuration()).deserialize(json.dumps(data), response_type, "application/json")


def _authorization(configuration: Configuration, auth_settings: list[str]) -> str | None:
    headers: dict[str, str] = {}
    ApiClient(configuration).update_params_for_auth(headers, [], auth_settings, "/", "GET", None)
    return headers.get("Authorization")


class TestAuthFallback:
    API_KEY = Configuration(username="key", password="x")
    OAUTH = Configuration(access_token="token")

    @pytest.mark.parametrize("auth_settings", [["oauth"], ["basic"], ["basic", "oauth"]])
    def test_sends_whichever_credentials_are_configured(self, auth_settings: list[str]) -> None:
        assert (_authorization(self.API_KEY, auth_settings) or "").startswith("Basic ")
        assert _authorization(self.OAUTH, auth_settings) == "Bearer token"

    def test_documented_scheme_wins_when_both_are_configured(self) -> None:
        both = Configuration(username="key", password="x", access_token="token")

        assert (_authorization(both, ["basic"]) or "").startswith("Basic ")
        assert _authorization(both, ["oauth"]) == "Bearer token"

    def test_sends_nothing_to_unauthenticated_endpoints(self) -> None:
        assert _authorization(self.API_KEY, []) is None

    def test_sends_nothing_when_nothing_is_configured(self) -> None:
        assert _authorization(Configuration(), ["oauth"]) is None


def test_query_datetimes_have_no_fractional_seconds() -> None:
    client = BambooHRClient().with_api_key("key").for_company("acme").build()
    since = datetime(2026, 1, 1, 8, 30, 15, 123456, tzinfo=timezone.utc)

    with (
        patch.object(ApiClient, "call_api", side_effect=RuntimeError("stop before sending")) as call_api,
        pytest.raises(RuntimeError, match="stop before sending"),
    ):
        client.change_tracking().get_changed_employee_ids(since=since)

    url = call_api.call_args.args[1]
    assert "since=2026-01-01T08%3A30%3A15%2B0000" in url


class TestResponseRepair:
    def test_integer_sent_as_string(self) -> None:
        company = _deserialize({"id": "42", "name": "Acme"}, "MetaCompanyPropertiesResponse")

        assert company.id == 42
        assert company.name == "Acme"

    def test_integer_sent_as_string_in_nested_list(self) -> None:
        result = _deserialize({"options": [{"id": "1", "name": "Alabama"}]}, "StateProvinceResponseSchema")

        assert result.options[0].id == 1

    def test_empty_map_sent_as_list(self) -> None:
        assert _deserialize([], "Dict[str, TrainingCategory]") == {}

    def test_unset_scalar_sent_as_list(self) -> None:
        types = _deserialize({"7": {"id": "7", "name": "Safety", "dueFromHireDate": []}}, "Dict[str, TrainingType]")

        assert types["7"].id == 7
        assert types["7"].due_from_hire_date is None

    @pytest.mark.parametrize("model", ["GoalsAggregateV11", "GoalsAggregateV12"])
    def test_list_sent_without_its_wrapper_object(self, model: str) -> None:
        goal_filter = {"id": "status-inProgress", "name": "In Progress", "count": 1, "actions": {"canEditGoal": True}}

        bare = _deserialize({"canAlign": True, "filters": [goal_filter], "goals": []}, model)
        wrapped = _deserialize({"canAlign": True, "filters": {"filters": [goal_filter]}, "goals": []}, model)

        assert bare == wrapped
        assert bare.filters.filters[0].count == 1
        assert bare.goals == []

    def test_real_mismatch_still_raises(self) -> None:
        with pytest.raises(ValidationError):
            _deserialize({"id": "not a number"}, "MetaCompanyPropertiesResponse")

    def test_valid_response_is_not_converted(self) -> None:
        with patch("bamboohr_sdk.api_client._repair_response") as repair:
            _deserialize({"id": 42, "name": "7"}, "MetaCompanyPropertiesResponse")

        repair.assert_not_called()
