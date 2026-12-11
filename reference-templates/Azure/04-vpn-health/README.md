# Azure — Vpn Health

Counts non-Connected VPN connections, not per-tunnel redundancy or data-path success.

Native YAML. Default fixture contains two synthetic records with one flagged finding. Run `ansible-playbook -i localhost, playbook.yml --syntax-check`, then `ansible-playbook -i localhost, playbook.yml` for offline verification. Live mode requires the appropriate authenticated provider CLI, read-only access, explicit approved scope and typed JSON/YAML `confirm_live: true`, `mode: read`. No secrets in variables or logs. AWS/GCP results limited to 100 provider items and may be partial. Do not equate zero findings with safety.

[Official CLI reference](https://learn.microsoft.com/en-us/cli/azure/network/vpn-connection).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
