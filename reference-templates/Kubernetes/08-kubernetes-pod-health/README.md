# Kubernetes pods health

Counts unsuccessful or non-ready pods; completed Succeeded jobs are not flagged. Namespace scopes list pods RBAC. Default mock checks two records and expects one finding. `ansible-playbook -i localhost, playbook.yml --syntax-check` and default invocation are offline. Live `mode: read`, typed `confirm_live: true`, explicit absolute kubeconfig and context required; pod scope also requires approved namespace. Do not embed kubeconfig, tokens or CA private keys. Only aggregate counts are reported. Readiness is not end-to-end health.

[Official kubectl reference](https://kubernetes.io/docs/reference/kubectl/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
