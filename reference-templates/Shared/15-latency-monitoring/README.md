# Network latency monitoring

Five short iputils ping requests from approved Linux controller; extracts average RTT and loss from English CLI output. No result is inconclusive. Compare time-series baseline, jitter, loss and application tests.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
