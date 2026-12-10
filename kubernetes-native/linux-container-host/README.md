# Ansible Linux Container Host Provisioning


Prepare explicitly approved Ubuntu/Debian systemd hosts with distribution-packaged
containerd from configured signed repositories; ensure the service is enabled
and started. No external installation scripts, broad package upgrades, firewall
changes, swap changes, kernel configuration, service restarts or privileged
containers. One host at a time. Ansible fact checks verify OS family and service
manager, and apt refuses untrusted packages and automatic package removal.
Require pre-existing Python/SSH access and python3-apt on the target.
This is host/runtime installation only, not a Kubernetes worker configuration
(cgroup driver, CNI, kubelet and cluster join are separate changes).

Offline render using fictional documentation-only inventory:
```bash
ansible-playbook -i linux-container-host/inventory.example.yml linux-container-host/provision.yml
python3 -B run_batch3_tests.py
```
Run from kubernetes-native under a supported Linux controller. The default
render stops before SSH/fact gathering. Prepare a private approved inventory
and --limit matching the intended hosts. For review use --check and supply
run_mode=check plus approved_hosts as a JSON list of inventory names.
Apply requires run_mode=apply, approved_hosts and confirm_host_changes=true.
Use an authorized SSH identity, host key verification and narrow sudo rights.
Check mode may not predict service startup when containerd is absent; it skips
that preview and does not refresh apt cache. Inspect package and service status
after apply, validate runtime health and document partial changes. Do not remove
containerd blindly; assess active workloads and approved rollback.
No remote host was contacted during tests.
