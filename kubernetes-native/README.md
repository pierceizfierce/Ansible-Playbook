# Native Kubernetes Ansible automation

The [application deployment](application-deployment/) and [network policy deployment](network-policy-deployment/)
projects use actual kubernetes.core.k8s modules with explicit execution gates.
Default render mode contacts no cluster. Use a supported Linux controller and trusted kubeconfig.
Check mode and apply mode require the pinned SDK and collection.

```bash
ansible-galaxy collection install -r requirements.yml
python -m pip install -r requirements.txt
python3 -B run_tests.py
```

## Batch 2 â€” Cloud networking and Kubernetes operations

| Project | Purpose |
|---|---|
| [Namespace and RBAC](./namespace-rbac/) | Restricted namespace, read-only ServiceAccount and Role |
| [ConfigMap Management](./configmap-management/) | Reconcile whitelisted non-secret settings |

Run `python3 -B run_batch2_tests.py` after installing the collection requirements.

## Batch 3 â€” Ingress, service paths, observability and operations

| Project | Purpose |
|---|---|
| [Rolling Deployment](./rolling-deployment/) | Guarded image update and rollout validation |
| [Linux Container Host](./linux-container-host/) | Allowlisted distro package and service setup |

Run `python3 -B run_batch3_tests.py` for offline guardrail tests.

## Batch 4 — Hybrid connectivity, diagnostics and operations

- [Container Runtime Configuration](./container-runtime-configuration/)
- [Kubernetes Health Validation](./kubernetes-health-validation/)

## Batch 5 — Cloud diagnostics and workload operations

- [Azure Vm Configuration](./azure-vm-configuration/)
- [Linux Network Hardening](./linux-network-hardening/)
- [Kubernetes Certificate Audit](./kubernetes-certificate-audit/)

## Batch 6 — Cloud diagnostics and workload operations

- [Gcp Vm Configuration](./gcp-vm-configuration/)
- [Infrastructure Patch Automation](./infrastructure-patch-automation/)
- [Hybrid Network Backup](./hybrid-network-backup/)
