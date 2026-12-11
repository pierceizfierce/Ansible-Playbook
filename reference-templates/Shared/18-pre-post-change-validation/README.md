# Pre/post network change validation

Uses operator-collected structured JSON evidence from same scope. Requires private directory and files as in drift template. Tests are booleans with strict true requirement, missing checks count as failures. Verify timestamps, device/software and traffic path evidence independently. A post failure is a stop/rollback decision for approved runbook, not automatic remediation. This template is comparison only, not a live probe.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
