# Multi-cloud network inventory

Authenticated official CLIs with read-only policies, explicit AWS profile/region, Azure subscription/resource group and GCP project. Counts VPCs/VNets only, not full topology; AWS/GCP capped at 100, Azure group scoped. No raw topology or credentials published.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
