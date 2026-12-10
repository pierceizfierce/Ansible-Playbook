# Security — Linux Network Security Hardening

Use a private approved inventory, SSH host key verification and narrowly scoped sudo. Render is default and contacts no host. For live check set run_mode=check, approved_hosts list and --check. Apply requires run_mode=apply and confirm_host_changes=true. No actual host changed during tests. This changes network behavior. Review interface-specific settings, routing role, console access, rollback and maintenance window; never execute against a router or production host without change approval.
