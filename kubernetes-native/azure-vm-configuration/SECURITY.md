# Security — Azure VM Configuration Management

Use a private approved inventory, SSH host key verification and narrowly scoped sudo. Render is default and contacts no host. For live check set run_mode=check, approved_hosts list and --check. Apply requires run_mode=apply and confirm_host_changes=true. No actual host changed during tests. Package install may incur connectivity/dependency impact; inspect prior state and do not blindly remove shared packages.
