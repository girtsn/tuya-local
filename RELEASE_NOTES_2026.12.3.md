# 2026.12.3

- Log one warning per device during a continuous status-refresh outage caused by Tuya network errors 901 or 905. Repeated failures are logged at debug level, and the next successful status read logs recovery at info level. Device availability and retry behavior are preserved.
