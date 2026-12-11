# Security — Ansible Kubernetes Rolling Deployment

Explicit trusted context and TLS, immutable image digests, ownership and prior
image checks, optimistic concurrency JSON Patch and explicit acknowledgement.
Example Role is limited to the named Deployment get/patch and is not bound.
Do not log or commit private kubeconfigs, identities, manifests or image metadata.
Review admission controls and change/rollback plan. Render mode is offline;
check mode uses the live API without intentionally modifying the object.
