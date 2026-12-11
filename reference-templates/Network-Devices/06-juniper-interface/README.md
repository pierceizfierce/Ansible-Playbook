# Juniper Interface

Junos candidate description change only; no admin-state or link settings. Review interface role and AE membership, current description, candidate and commit confirmed/rollback procedure.

Default native YAML builds only candidate CLI strings on localhost. A vendor module render was avoided because the installed connection plugin can require device transport even in render mode; no device contacted. Review the candidate before production. Capture exact previous configuration, review dependencies and schedule change window. After approved manual change, inspect intended config, management reachability and affected traffic. Restore exact previous configuration if validation fails; do not delete existing VLAN/interface. No automatic execution, commit or save.

Optional vendor resource-module reference: [junipernetworks.junos.junos_interfaces](https://docs.ansible.com/projects/ansible/latest/collections/junipernetworks/junos/junos_interfaces_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
