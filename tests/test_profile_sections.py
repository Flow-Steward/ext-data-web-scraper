"""Native profile pages edit disjoint settings without replacing the other pages."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
import yaml
from connection_form_sim import edit_values, field_path, field_visible, prepare_connection_save
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def test_native_page_forms_match_the_canonical_field_source():
    script = ROOT / ".github/scripts/build_profile_pages.py"
    spec = importlib.util.spec_from_file_location("build_profile_pages", script)
    builder = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(builder)
    for name, generated in builder.render().items():
        assert (ROOT / "ui/components" / name).read_text() == generated


def forms():
    manifest = yaml.safe_load((ROOT / "ui/ui_manifest.yaml").read_text())
    result = {}
    for row in manifest["pages"]:
        page_file = ROOT / "ui" / row["ref"]
        page = yaml.safe_load(page_file.read_text())
        for component in page["components"]:
            form = yaml.safe_load((page_file.parent / component["ref"]).read_text())
            if form["type"] == "connection_form":
                result[page["page_id"]] = form
    return result


def test_native_pages_partition_existing_fields_without_changing_their_contract():
    grouped = forms()
    assert set(grouped) == {"profiles", "profile_defaults", "profile_network"}
    source = yaml.safe_load((ROOT / "ui/components/profile_connection_form.yaml").read_text())
    expected = {field_path(field): field for field in source["fields"]}
    actual = [field for form in grouped.values() for field in form["fields"]]
    assert len(actual) == len(expected)
    assert {field_path(field): field for field in actual} == expected
    assert {field_path(field) for field in grouped["profiles"]["fields"]} == {
        "display_name",
        "profile_name",
        "service_url",
        "service_token",
        "request_timeout_seconds",
        "webhook_url",
        "webhook_signing_secret",
    }


@pytest.mark.parametrize("page_id", ["profile_defaults", "profile_network"])
def test_advanced_page_edits_preserve_unrelated_config_and_secrets(page_id):
    form = forms()[page_id]
    original = {
        "service_url": "http://web-scraper:8080",
        "profile_name": "Saved profile",
        "webhook_url": "http://runtime:8080/webhook/workflows/events",
        "default_max_concurrency": 4,
        "default_max_retries": 7,
        "proxy_tier1_provider": "generic",
        "proxy_tier1_host": "proxy.example.test",
        "proxy_tier1_port": 3128,
        "proxy_tier1_protocol": "http",
        "proxy_tier1_auth_mode": "user_password",
        "proxy_tier1_session_mode": "sticky",
        "solver_provider": "capsolver",
        "solver_max_solves_per_job": 8,
    }
    existing = {"connection_id": "saved-profile", "connection_config": original}
    values = edit_values(form, original, "saved-profile")
    if page_id == "profile_defaults":
        values["default_max_concurrency"] = "6"
        expected = {**original, "default_max_concurrency": 6}
    else:
        values["proxy_tier1_host"] = "replacement.example.test"
        expected = {**original, "proxy_tier1_host": "replacement.example.test"}
    config, typed_secrets = prepare_connection_save(form, values, existing)
    # Optional empty controls may remain absent; every original stored value
    # outside this page must survive, and no secret is cleared or re-sent.
    assert all(config[key] == value for key, value in expected.items())
    assert typed_secrets == {}
    connection_type = yaml.safe_load((ROOT / "contracts/connection_types.yaml").read_text())[
        "connection_types"
    ][0]
    assert not list(Draft202012Validator(connection_type["config_schema"]).iter_errors(config))


def test_advanced_create_guard_runs_only_before_a_profile_is_selected():
    for page_id in ("profile_defaults", "profile_network"):
        form = forms()[page_id]
        guard = form["data"]["pre_save_actions"][0]
        assert guard["action_id"] == "require_saved_profile"
        assert "values_fields" not in guard  # no credentials sent to the guard
        condition = {"visible_if": guard["run_when"]}
        assert field_visible(condition, {})
        assert field_visible(condition, {"connection_id": ""})
        assert not field_visible(condition, {"connection_id": "saved-profile"})


def test_incomplete_profile_creation_is_rejected_without_service_access():
    from conftest import make_payload
    from handlers.router import handle_request

    payload = make_payload(
        "require_saved_profile", service_url="https://unused.example.test", connection=False
    )
    response = handle_request(payload)
    assert response["ok"] is False
    assert response["error_code"] == "invalid_payload"
    assert "Edit" in response["error"] and "Profiles" in response["error"]
    assert response["definitely_no_external_effect"] is True
