# Legacy playbook remediation

These are educational examples, not approved production change runbooks.
The six earlier failing files were modernized without contacting any infrastructure.
The original examples remain in Git history. Broad firewall rules, unsupported mixed
vendor commands, automatic package upgrades and unreviewed domain operations are
not executed by default. Aruba OS family and FMC/FTD versus ASA must be established
before configuration. Device-side idempotency, authentication, changes and reboot
behavior require an approved lab and are not verified by syntax checks.

Official module documentation:
- https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_config_module.html
- https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_vlans_module.html
- https://docs.ansible.com/projects/ansible/latest/collections/microsoft/ad/membership_module.html
- https://docs.ansible.com/projects/ansible/latest/collections/microsoft/ad/domain_module.html
