# Linux patch management

Approved Debian/Ubuntu systemd workload hosts, one at a time; allowlist existing packages only, no wildcards, broad upgrade or reboot. Default render no SSH. Review current installed versions, signed repos, backups, maintenance window, dependencies and rollback before live apply. `mode: check` plus `--check` and typed `confirm_live: true`, inventory/approved_hosts and specific packages; `mode: apply` also requires `acknowledge_patch_window: true`. Prevent automatic service starts during package installation where honored; package scripts can still have effects. Verify application, services, network and reboot marker afterward. Rollback may require tested snapshot or approved package downgrade; do not auto-reboot. [Official apt module](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/apt_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
