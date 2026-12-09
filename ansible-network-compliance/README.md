# Ansible Network Configuration Compliance
Read-only IOS/IOS-XE config collection with Ansible plus Python policy verification. Mock NTP 10.80.20.20, syslog 10.80.20.30, router 192.0.2.11. Run `python audit.py --demo` and `python -m unittest discover -s tests -v`. Demo intentionally fails three controls. Python 3.11+, no credentials.
## Real collection
Linux/WSL/controller with supported Ansible and collections: `ansible-galaxy collection install -r collections/requirements.yml`. Use an authorized private inventory, verified known_hosts, approved read-only command role and SSH agent or approved Ansible Vault. Review playbook and run syntax check with `ansible-playbook -i inventory.example.yml collect.yml --syntax-check`. Only after approval, run collection with explicit approved_collection true and limit to approved hosts. Output is protected controller evidence, not a sanitized export. Use fresh private directory; force false preserves earlier files. Sanitize banners and secrets before analysis; do not commit.
## Design
Global lines versus indented VTY blocks; explicit config intent only, not effective AAA, ACL, DNS/NTP reachability or SNMP user verification. Truncated/banner exports become UNKNOWN. VTY ranges are observed, not complete platform inventory; verify all expected lines. Exit 0 pass, 1 baseline deviation, 2 missing/error. No automatic remediation; see remediation-review.md.
## References
[IOS command](https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_command_module.html), [network_cli](https://docs.ansible.com/projects/ansible/latest/collections/ansible/netcommon/network_cli_connection.html), [Cisco SNMP security](https://www.cisco.com/c/en/us/about/trust-center/resilient-infrastructure/resilient-infrastructure-security-warnings-reference.html).
Offline Python tests run locally; Ansible execution/syntax validation requires supported controller and collections, not performed here.

## Example controller invocation (authorized lab only)
ansible-playbook -i private/atlas-inventory.yml collect.yml --limit atlas-edge -e approved_collection=true

The private inventory is intentionally not provided; inventory.example.yml contains fictional values. Verify host keys and command permissions, and choose a fresh evidence destination before running.
