# Development, compatibility and releases

Read AGENTS.md, current README/release notes, relevant source/tests and active work before changes. This repository owns `tuya_local` implementation requirements. The owner's private Home Assistant hub coordinates shared interfaces and worker claims; public contributors do not need private household data. Home AI is outside that ecosystem project.

## Requirements and contracts

Preserve existing behavior, public APIs, HA registry identity, Recorder IDs/units/history and persistent stores. Distinguish physical measurements, configuration, derived diagnostics and estimates. Review consumers before changing source semantics. Keep administrator-only APIs, bounded cloud/Recorder load, graceful unavailable/restart behavior, versioned frontend assets and mobile navigation. Household mappings and runtime evidence belong in private configuration; public tests are synthetic.

## Worker protocol

Record task acceptance, exact base, unique branch, path/contract resources and next action on the task issue; central task tracking is the fallback when repository Issues are disabled. Owner ecosystem workers reserve overlapping paths and `@release` using current hub claims ledger SHA compare-and-swap. No automatic claim expiry. Use scoped PRs, inspect concurrent work, reconcile moved bases, require exact checks and expected-head merge, then verify main. Hand over actual evidence and blockers.

## Automated publication

After exact validation and merge to current `main`, create `release/vVERSION` at that exact current default SHA. The existing release workflow validates before qualification. Never put unmerged code on a release branch, reuse an old release branch or tag by hand.

Policy: `.github/release-policy.json`; guard: `.github/release_guard.py`; tests: `python -m unittest discover -s .github -p test_release_guard.py -v`. Canonical guard/test copies are versioned in the private coordination hub and read-only drift audit checks hashes; update intentional guard changes together. There is no runtime dependency on the hub or a private reusable action.

The guard verifies origin/event, successful current default-branch source, manifest/tag agreement, stable numeric ordering and immutable release inventory. Existing stable versions are skipped only when both `custom_components/tuya_local` and `hacs.json` match the existing tag exactly. A runtime/distribution change without a new version fails. A tag without a stable release is investigated, never retargeted. New versions require `RELEASE_NOTES_{version}.md` (replace the version placeholder where present). Preserve existing source/ZIP HACS layout. Publishers are serialized and never cancel an in-flight publication. Do not merge unrelated default-branch changes while qualification runs.

Documentation/tests/workflow-only improvements with identical installable content require no artificial integration upgrade. Any changed runtime or distribution metadata requires a new integration version and successful publication. Record exact candidate/main SHA, successful validation and publisher runs, actual release/tag and limitations; verify publication by readback. CI/release is not installation or live acceptance. Back up before a later owner-performed HACS upgrade, preserve config entries and history, restart when required, and record installed files/loaded version/functional checks independently. No automatic Recorder repair or physical-setting changes are authorized by governance work.

## Audit follow-up

2026-12-08 governance: coordination/release safeguards only, unless a separately noted metadata candidate is present. Existing source fixtures/lifecycle coverage and repository licence/topics/Issues status must be assessed honestly; do not mask new validation failures or invent upstream licences. Current exact validation workflows remain authoritative. Four forks have Issues disabled; use central issue #3 for administration follow-up. Missing live evidence remains explicitly unknown.

## Supported-Core test baseline

Tests use Home Assistant's official [`pytest-homeassistant`](https://github.com/home-assistant/core/blob/2026.11.0/packages/pytest-homeassistant/README.md), pinned to 2026.11.0 for normal `uv run pytest`. The old `pytest-homeassistant-custom-component` package directs users to this replacement and must not coexist with it. Imports use `pytest_homeassistant`; its documented bootstrap configuration lets Core install its httpx alias before HTTP mocks load. No Core-private APIs or installed dependencies are patched.

The Python CI and release qualification run the full suite against both the declared minimum Core 2026.11.0 and current stable baseline 2026.12.1, with the matching published official fixture package. `uv run --with "pytest-homeassistant[infrared]==2026.12.1" pytest` selects the latter without changing the project's minimum pin; the infrared extra provides the matching test dependency. Advance the current stable matrix pin deliberately alongside a successful full qualification. YAML/translation-only checks and lint use the default supported minimum.

`.github/check_test_core.py` rejects a Core below `hacs.json`, mismatched Core/fixture releases, the obsolete overlapping plugin and an unintended matrix baseline. The minimum job must test the exact declared minimum. Its negative regressions are in `tests/test_test_environment.py`. Python and frontend CI run on every PR, with distinct minimum/current, HACS, hassfest and frontend check names so repository protections can require the actual gates. Keep all existing tests enabled and preserve installable code/version when changing the test framework. No runtime climate getter, device profile, HACS metadata, historical data or physical settings changed in this migration. Coordination history is in the owner's private issue #9.
