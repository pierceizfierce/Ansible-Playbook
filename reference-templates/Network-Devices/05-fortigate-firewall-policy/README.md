# FortiGate firewall policy candidate

Native YAML renders a **disabled** FortiOS policy candidate only. No device connection or modification. Assumes policy-based IPv4 forward traffic in approved VDOM, exact existing address objects, interfaces, HTTPS service and no source NAT. Confirm policy ID unused, policy order, NAT mode, return path, inspection/security profiles, logging and ownership. Never overwrite existing policy ID. Review candidate and validate in lab before enabling under CAB. Verify authorized HTTPS works and unauthorized flows remain blocked; rollback only newly created policy or restore reviewed prior policy/order. No deploy or activation in playbook. [FortiOS policy CLI](https://docs.fortinet.com/document/fortigate/latest/cli-reference/333889629/config-firewall-policy).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
