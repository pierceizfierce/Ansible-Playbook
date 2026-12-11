# Kubernetes disaster recovery validation

Compares explicit primary and recovery contexts with same namespace. Requires list deployments and PVCs in both; evaluates availability/binding evidence only, no restore, failover, writes or secret reads. Separate isolated restore test, integrity checks, traffic validation and measured recovery time required to claim RTO/RPO.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

[Official reference](https://kubernetes.io/docs/concepts/storage/persistent-volumes/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
