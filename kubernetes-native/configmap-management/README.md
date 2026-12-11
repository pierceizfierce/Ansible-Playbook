# Ansible Kubernetes ConfigMap Management


Reconcile a named ConfigMap containing only non-secret application settings:
LOG_LEVEL, FEATURE_ENABLED, TIMEOUT_SECONDS. Validate enum/boolean/numeric
bounds and serialize values as Kubernetes strings. Existing unrelated objects
are rejected; do not force ownership conflicts.

From kubernetes-native:
```bash
ansible-playbook -i localhost, configmap-management/reconcile.yml
python3 -B run_batch2_tests.py
```
Render is offline. For preview specify external JSON vars target_namespace,
config_name, kubeconfig_path, kube_context, settings and run_mode=check;
invoke --check. For authorized apply set run_mode=apply and confirm_context.
Namespace must already exist. Kubernetes ConfigMap is not a Secret; never use
it for passwords, tokens, credentials or personal data. An environment-variable
consumer generally needs a rollout to see new settings; mounted volumes have
different refresh behavior. This playbook deliberately does not restart
workloads. Validate application behavior and use prior approved config to roll back.
