# Kubernetes Persistent Storage Health

Counts PVCs not in Bound phase. Pending can be normal with WaitForFirstConsumer; binding does not prove volume mount, data durability, or I/O health. Namespaced list PVC RBAC only.

Default mock mode has two synthetic records and one flagged finding. `ansible-playbook -i localhost, playbook.yml --syntax-check` and default execution are offline. Live read requires approved CLI identity, required read permissions, explicit scope, `mode: read` and typed `confirm_live: true`. Reports sanitized counts; no raw topology or credentials. [Official reference](https://kubernetes.io/docs/concepts/storage/persistent-volumes/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
