# Security — Ansible Linux Container Host Provisioning

Explicit inventory allowlist, single-host serial execution, local render and
pre-connection gates. Do not disable host key checking or embed SSH passwords,
private key paths/content or sudo credentials. Install only signed distro
packages, fail on required removals, no automatic module dependency install.
Apply only to dedicated approved test hosts after package conflict and workload
review. No configuration of runtime sockets or remote API exposure.
