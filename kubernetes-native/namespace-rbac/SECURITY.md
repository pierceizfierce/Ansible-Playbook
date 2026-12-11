# Security — Ansible Kubernetes Namespace and RBAC Configuration

Render mode is the default and does not access a cluster. Check mode requires
--check and explicit trusted context/kubeconfig; apply requires exact context
confirmation. TLS is retained, server-side apply does not force field ownership
conflicts, and raw API outputs are suppressed. Keep real kubeconfig and private
variables outside Git. The ownership label guard reduces accidental changes,
not authorization; review labels and permissions independently. No actual
cluster was contacted in testing.

Namespace and RBAC operations are privileged. Use approved admin workflows. The provided Role is the resulting read-only ServiceAccount permission set, not a cluster-admin grant. The namespace label guard is not a substitute for independent approval.
