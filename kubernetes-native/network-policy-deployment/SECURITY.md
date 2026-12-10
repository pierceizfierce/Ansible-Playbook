# Security — Ansible Kubernetes Network Policy Deployment

Use a dedicated authorized lab namespace, an explicit trusted kubeconfig,
and exact context. TLS validation remains enabled. Default render mode is offline.
Check mode consults an actual cluster without intentionally writing objects; apply
requires confirmation. Server-side apply does not force ownership conflicts.
The playbooks suppress raw API error output and surface a bounded failure message.
Do not commit real kubeconfigs, credentials, or private input files. Review the
example Role and bind only to the intended operator identity, not cluster-admin.
Azure RBAC for Kubernetes authorization may require separately scoped Azure RBAC.

A NetworkPolicy is change-producing and may isolate workloads; use a dedicated namespace, explicit impact acknowledgement, and rollback evidence before write.
