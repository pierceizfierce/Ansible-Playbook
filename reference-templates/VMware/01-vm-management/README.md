# VMware VM management (power on only)

Native YAML defaults to render, no vCenter call. Requires reviewed inventory UUID/datacenter and CA trust, installed pinned collection and Python dependencies, scoped power-on privilege, external short-lived credentials through VMWARE_USER/VMWARE_PASSWORD, `mode: apply`, typed `confirm_live: true` and `change_window_reviewed: true`. No shutdown, reboot or deletion. Verify application and guest readiness separately. A rollback power-off is a separate approved action, never automatic. [Official vm_powerstate](https://docs.ansible.com/projects/ansible/latest/collections/vmware/vmware/vm_powerstate_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
