"""Ensure CI qualifies the intended supported Core with matching official fixtures."""

from pathlib import Path
from runpy import run_path

import pytest

qualify_versions = run_path(
    Path(__file__).parents[1] / ".github" / "check_test_core.py"
)["qualify_versions"]


@pytest.mark.parametrize("actual", ["2026.11.0", "2026.12.1"])
def test_matching_supported_versions(actual):
    assert actual in qualify_versions("2026.11.0", actual, actual, expected=actual)


@pytest.mark.parametrize(
    ("actual", "fixtures", "options", "message"),
    [
        ("2026.10.4", "2026.10.4", {}, "below declared minimum"),
        ("2026.9.9", "2026.9.9", {}, "below declared minimum"),
        ("2026.11.0b4", "2026.11.0b4", {}, "below declared minimum"),
        ("2026.12.1", "2026.11.0", {}, "does not match official fixtures"),
        ("2026.11.0", "2026.11.0", {"legacy_present": True}, "fixtures overlap"),
        (
            "2026.12.1",
            "2026.12.1",
            {"expected": "2026.11.0"},
            "does not match requested baseline",
        ),
        (
            "2026.12.1",
            "2026.12.1",
            {"minimum_job": True},
            "Minimum job must test declared minimum",
        ),
    ],
)
def test_invalid_test_environment_is_rejected(actual, fixtures, options, message):
    with pytest.raises(ValueError, match=message):
        qualify_versions("2026.11.0", actual, fixtures, **options)
