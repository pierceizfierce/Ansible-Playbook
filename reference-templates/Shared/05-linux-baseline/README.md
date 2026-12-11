# Linux configuration baseline

Installs a minimal fixed diagnostics package set on explicitly approved Debian/Ubuntu hosts. Uses the existing signed distribution repositories; no upgrade, repository changes or reboot. Start with `ansible-playbook -i localhost, playbook.yml --syntax-check` and default render. For remote check/apply, use a reviewed inventory, SSH host verification, approved_hosts list, typed `confirm_live: true`, `mode: check` plus `--check`, or `mode: apply` after review. Do not target the controller. Verify packages and audit logs after changes; uninstall only after dependency review.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
