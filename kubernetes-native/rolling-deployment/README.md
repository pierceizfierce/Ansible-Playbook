# Ansible Kubernetes Rolling Deployment


Updates only one named container image in an existing lab-owned Deployment
 using a JSON Patch test of resourceVersion, container name and expected
 prior image. No broad deployment replace, no forced conflicts. Refuses
 unavailable deployment baselines, missing ownership, non-RollingUpdate
 or nonzero maxUnavailable, and fewer than two desired replicas.
 Both current/new image digests must be reviewed and explicitly supplied.
 Default render (synthetic image tags) does not connect:
```bash
ansible-playbook -i localhost, rolling-deployment/rollout.yml
python3 -B run_batch3_tests.py
```
For check, supply a private JSON extra-vars file containing target_namespace,
deployment_name, container_name, expected_current_image, new_image, kubeconfig_path,
kube_context and run_mode=check; use --check. For approved apply supply exact
confirm_context, acknowledge_rollout=true, run_mode=apply and omit --check.
Poll observed generation, updated/available replica count and exact approved
image, bounded by 30 retries. Concurrent updates or HPA changes can affect
readiness checks; review current state before any retry. No automatic rollback:
if needed and approved, run the same workflow with the prior reviewed digest
as new_image and actual current digest as expected_current_image. Verify live
application/traffic health and PodDisruptionBudget separately.
No live Deployment was modified during tests.
