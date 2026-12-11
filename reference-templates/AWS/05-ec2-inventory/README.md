# AWS virtual machine inventory

Read-only provider CLI with explicit account/project and region/group scope. Default mock mode returns two example records. Live access requires an approved authenticated CLI, least privilege, `mode: read` and typed `confirm_live: true`. AWS/GCP return bounded records; Azure group scope may be larger. Inventory is not a health check. Raw state and identifiers are suppressed.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`.

[Official CLI reference](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-instances.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
