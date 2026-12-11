# Kubernetes Service Health

Counts non-ready, terminating or unknown EndpointSlice endpoints. Endpoint readiness does not prove service reachability; zero endpoints is inconclusive. Requires namespaced list endpointslices RBAC.

Default mock mode has two synthetic records and one flagged finding. `ansible-playbook -i localhost, playbook.yml --syntax-check` and default execution are offline. Live read requires approved CLI identity, required read permissions, explicit scope, `mode: read` and typed `confirm_live: true`. Reports sanitized counts; no raw topology or credentials. [Official reference](https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
