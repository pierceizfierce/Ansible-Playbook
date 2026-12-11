# Network interface monitoring

Read Linux `ip -j -s link show dev` from controller only, one explicit interface and `stats64`. Mock by default; approved live `mode: read` with `confirm_live: true`. Counters are cumulative, not rates; nonzero errors may be historical. Validate deltas, link state, driver/physical counters and traffic impact. Requires iproute2 on Linux. No counter resets, configuration or probing.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
