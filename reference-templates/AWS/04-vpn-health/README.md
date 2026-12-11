# AWS — Vpn Health

Counts returned non-UP tunnel telemetry; absence of telemetry is not healthy, nor is BGP/data path verified.

Native YAML. Default fixture contains two synthetic records with one flagged finding. Run `ansible-playbook -i localhost, playbook.yml --syntax-check`, then `ansible-playbook -i localhost, playbook.yml` for offline verification. Live mode requires the appropriate authenticated provider CLI, read-only access, explicit approved scope and typed JSON/YAML `confirm_live: true`, `mode: read`. No secrets in variables or logs. AWS VPN query is scoped to one explicit VPN connection ID; returned tunnel telemetry may be partial. Do not equate zero findings with safety.

[Official CLI reference](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-vpn-connections.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
