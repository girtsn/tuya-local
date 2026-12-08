"""Require matching official fixtures and a supported Home Assistant test Core."""

import json
import os
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from packaging.version import Version


def qualify_versions(
    minimum, actual, fixtures, *, legacy_present=False, expected=None, minimum_job=False
):
    """Reject unsupported, mixed or accidentally substituted test environments."""
    minimum, actual, fixtures = map(Version, (minimum, actual, fixtures))
    if legacy_present:
        raise ValueError(
            "Remove pytest-homeassistant-custom-component; fixtures overlap"
        )
    if actual < minimum:
        raise ValueError(f"Test Core {actual} is below declared minimum {minimum}")
    if actual != fixtures:
        raise ValueError(
            f"Test Core {actual} does not match official fixtures {fixtures}"
        )
    if expected is not None and actual != Version(expected):
        raise ValueError(
            f"Test Core {actual} does not match requested baseline {expected}"
        )
    if minimum_job and actual != minimum:
        raise ValueError(
            f"Minimum job must test declared minimum {minimum}, got {actual}"
        )
    return (
        f"Test Home Assistant {actual}; official fixtures {fixtures}; minimum {minimum}"
    )


def main():
    minimum = json.loads(Path("hacs.json").read_text())["homeassistant"]
    try:
        version("pytest-homeassistant-custom-component")
        legacy_present = True
    except PackageNotFoundError:
        legacy_present = False
    try:
        result = qualify_versions(
            minimum,
            version("homeassistant"),
            version("pytest-homeassistant"),
            legacy_present=legacy_present,
            expected=os.environ.get("TEST_HA_VERSION"),
            minimum_job=os.environ.get("TEST_HA_BASELINE") == "minimum",
        )
    except (ValueError, PackageNotFoundError) as err:
        raise SystemExit(str(err)) from err
    print(result)


if __name__ == "__main__":
    main()
