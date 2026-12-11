# 2026.12.4

The Towel Dryers panel now uses the Home Assistant device name and falls back to the schedule entity prefix. To change the label, rename the device in Home Assistant. Devices sort by label.

Temperature readings use matching entity IDs or a unique sensor on the same registered device. A conflicting or ambiguous match stays unavailable. If an old display alias no longer resolves, check the device assignment or restore the standard entity suffix. Existing entity IDs, saved options, schedules and measurements are unchanged. No migration or device command runs during upgrade.

The repository now includes local confidentiality checks and read-only CI. Tests use documentation addresses.
