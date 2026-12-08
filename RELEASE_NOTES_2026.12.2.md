# Tuya Local 2026.12.2

Fix climate entity setup on supported Home Assistant releases that use the original temperature properties. The fork's newer native temperature getters are now exposed through the legacy API only when Core lacks the native API. Device units (including Fahrenheit), current/target/range values and missing measurements are preserved. Newer Core retains its own native/display conversion. No equipment command is sent by this compatibility bridge.

Add synthetic unit/current/target/range regressions and full HA setup validation. Strengthen release qualification to include the full integration suite, device profiles, frontend, lint, HACS and hassfest. Releases require exact current default source, immutable tag/version checks, serialized publication and verified ZIP contents. Add ecosystem worker claims and handover guidance.

Existing domains, entity/unique/statistic IDs, configuration entries, schedules, source history, local keys and ZIP layout remain. Back up, install the published HACS version and restart HA; confirm climate entities and the Towel Dryers panel. CI and publication are verified separately from installation/live acceptance. Repository topics/Issues metadata exceptions are explicit pending administration; integration validators remain active.
