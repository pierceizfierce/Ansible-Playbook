# GCP — Vpn Health

Counts non-ESTABLISHED tunnel status; BGP, HA configuration and traffic require separate verification.

Native YAML. Default fixture contains two synthetic records with one flagged finding. Run `ansible-playbook -i localhost, playbook.yml --syntax-check`, then `ansible-playbook -i localhost, playbook.yml` for offline verification. Live mode requires the appropriate authenticated provider CLI, read-only access, explicit approved scope and typed JSON/YAML `confirm_live: true`, `mode: read`. No secrets in variables or logs. AWS/GCP results limited to 100 provider items and may be partial. Do not equate zero findings with safety.

[Official CLI reference](https://cloud.google.com/network-connectivity/docs/vpn/how-to/checking-vpn-status).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
