# OSPF passive-interface configuration audit

Read-only audit of one IOS XE OSPF process, passive-by-default and named exceptions. Not proof of runtime adjacency, interface-level OSPF, VRF behavior or route exchange. Install pinned collections using requirements.yml and use approved inventory with verified SSH host keys and command authorization.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

[Official reference](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_iri-default-passive-interface.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
