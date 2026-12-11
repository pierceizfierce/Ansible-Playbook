# Ansible Kubernetes Network Policy Deployment


Reconcile an ingress-only NetworkPolicy selecting lab-owned app=web Pods.
Only same-namespace app=client Pods are allowed to reach TCP 8080 by this policy.
Kubernetes policies are additive: other policies can allow traffic too. Egress
is unchanged. An enforcing CNI (e.g. Cilium or GKE Dataplane V2) is required.

From the parent directory:
```bash
ansible-galaxy collection install -r requirements.yml
python -m pip install -r requirements.txt
ansible-playbook -i localhost, network-policy-deployment/policy.yml
```
Render is offline. For live preview supply a private JSON extra-vars file with
target_namespace, policy_name, target_app, allowed_client, target_port,
kubeconfig_path, kube_context, and run_mode=check. Add --check.
For reviewed apply set run_mode=apply, confirm_context equal to kube_context,
and acknowledge_impact=true (JSON boolean). Remove --check only after reviewing
existing policies and approved traffic. A policy may disrupt application ingress.
Validate from intended and unintended source Pods; restore the previous policy
manifest if needed. No policy was applied during local testing.
