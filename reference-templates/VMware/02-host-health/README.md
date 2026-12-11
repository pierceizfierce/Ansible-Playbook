# VMware host health

Use pinned collection and required Python dependencies, authorized read-only vCenter account with external VMWARE_USER/VMWARE_PASSWORD and trusted vCenter certificates. Reads exact ESXi runtime state; no maintenance-mode, shutdown, migration or remediation.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

[Official reference](https://docs.ansible.com/projects/ansible/latest/collections/community/vmware/vmware_host_facts_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
