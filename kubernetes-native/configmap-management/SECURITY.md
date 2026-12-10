# Security — Ansible Kubernetes ConfigMap Management

Render mode is the default and does not access a cluster. Check mode requires
--check and explicit trusted context/kubeconfig; apply requires exact context
confirmation. TLS is retained, server-side apply does not force field ownership
conflicts, and raw API outputs are suppressed. Keep real kubeconfig and private
variables outside Git. The ownership label guard reduces accidental changes,
not authorization; review labels and permissions independently. No actual
cluster was contacted in testing.

The whitelist prevents arbitrary keys/values; use Kubernetes Secrets or a managed secret store for confidential configuration. Verify context, labels and rollout impact before live changes.
