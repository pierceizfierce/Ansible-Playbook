# BGP route advertisement audit

Checks explicit IPv4 CIDR rows advertised to one expected neighbor, not routes received or installed by peer. IOS may omit classful masks or wrap rows; verify independently. Do not change policies solely from parser. Install pinned collections using requirements.yml and use approved inventory with verified SSH host keys and command authorization.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

[Official reference](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/ip-routing/b-ip-routing/m_irg-bgp4.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
