"""Fail qualification when the installed test Core is below the HACS minimum."""

import json
from importlib.metadata import version
from pathlib import Path

from packaging.version import Version


def main():
    minimum = Version(json.loads(Path("hacs.json").read_text())["homeassistant"])
    actual = Version(version("homeassistant"))
    if actual < minimum:
        raise SystemExit(f"Test Core {actual} is below declared minimum {minimum}")
    print(f"Test Home Assistant {actual}; declared minimum {minimum}")


if __name__ == "__main__":
    main()
