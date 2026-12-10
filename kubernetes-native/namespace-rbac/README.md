# Ansible Kubernetes Namespace and RBAC Configuration


Create a restricted Pod Security namespace, a dedicated ServiceAccount with
token automount disabled, a read-only Role and its namespace-local RoleBinding.
The ServiceAccount can read Pod, Service, Deployment and EndpointSlice data;
it cannot read Secrets, modify workloads, or administer other namespaces.
No privileged ClusterRoleBinding or token issuance is created.

From kubernetes-native on a supported Linux controller:
```bash
ansible-playbook -i localhost, namespace-rbac/reconcile.yml
python3 -B run_batch2_tests.py
```
Use the existing pinned requirements.yml and requirements.txt. Default render
shows manifests without accessing a cluster. For check mode supply an external
JSON vars file containing target_namespace, service_account, policy_version,
kubeconfig_path, kube_context and run_mode=check, then use --check and -e @file.
If namespace doesn't exist, dependent RBAC objects cannot be previewed until it
exists; the playbook notes that. For approved apply set run_mode=apply,
confirm_context to the exact context and acknowledge_rbac=true.
Existing unrelated namespaces are refused. Restrict the operator to approved
cluster-level namespace creation and scoped service identity/RBAC management;
a namespace administrator may need to bootstrap the namespace first. RBAC
escalation checks still apply: do not grant broad escalate or bind to bypass them.
Roll back via reviewed prior manifests; do not delete the namespace blindly.
