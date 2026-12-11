# Kubernetes deployment management

Render by default. Approved `mode: plan` uses server-side dry-run (requires write authorization but persists no change); `mode: apply` scales exactly one existing deployment, rejects a stale current replica count, then watches rollout status. Both require typed `confirm_live: true`, explicit approved kubeconfig/context/namespace/deployment. Never run against HPA-managed replicas or without reviewing a maintenance window and change ticket. Rollback: inspect actual replicas and use the same guarded workflow with current and desired reversed only after approval; no automatic rollback. RBAC: get deployment, get/update or patch deployment scale, and get/watch deployment scoped to target name where practical. No cluster-admin required. Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and default render.

[Kubectl scale/rollout reference](https://kubernetes.io/docs/reference/kubectl/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
