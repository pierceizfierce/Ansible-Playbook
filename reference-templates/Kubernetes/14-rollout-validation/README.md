# Kubernetes rollout validation

Read-only named deployment GET, compare controller generation and desired/updated/available replicas. No rollout restart/undo. Scale-to-zero is reported inconclusive/unhealthy for this service example. Requires namespace-scoped get deployment permissions; snapshot not continuous rollout watch.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

[Official reference](https://kubernetes.io/docs/reference/kubectl/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
