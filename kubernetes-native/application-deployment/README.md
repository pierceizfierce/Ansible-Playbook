# Ansible Kubernetes Application Deployment


Deploy a restricted, rolling two-replica web Deployment and internal ClusterIP Service
using kubernetes.core.k8s. Existing namespace is required; the image must run under
UID/GID 101, support read-only root, use /tmp and listen on the selected port.

From the parent kubernetes-native directory on a Linux controller:
```bash
ansible-galaxy collection install -r requirements.yml
python -m pip install -r requirements.txt
ansible-playbook -i localhost, application-deployment/deploy.yml
```
Default execution renders only. For live review, create a private JSON extra-vars file
outside the repository with target_namespace, app_name, image (reviewed @sha256 digest),
kubeconfig_path, kube_context, and run_mode=check. Run with --check and -e @private.json.
For a reviewed change use run_mode=apply and confirm_context equal to kube_context,
and omit --check. Verify deployment rollout and service endpoint readiness separately.
Apply is not atomic: a Deployment can remain if Service reconciliation fails.
If rollback is needed, use the approved prior manifest/version and verify rollout.
Never blindly delete a namespace or replace an unrelated deployment.

See SECURITY.md and rbac-role.example.yaml. No actual cluster was used for tests.
