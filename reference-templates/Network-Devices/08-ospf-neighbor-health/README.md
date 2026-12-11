# Ospf Neighbor Health

Only explicitly expected full adjacencies are flagged; 2-WAY/DROTHER can be normal on multiaccess networks. Verify network type and designated router roles.

Native Ansible offline mock by default. `ansible-galaxy collection install -r requirements.yml`, then `ansible-playbook -i localhost, playbook.yml --syntax-check` and default invocation. Live read only with `mode: read`, approved host inventory, expected neighbors and typed `confirm_live: true`. SSH verified host keys and read-only AAA. No routing resets, changes or remediation. Missing/unparseable rows flag expected peers; verify with original CLI and version-specific format.

[IOS XE BGP guide](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_irg-basic-net-0.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
