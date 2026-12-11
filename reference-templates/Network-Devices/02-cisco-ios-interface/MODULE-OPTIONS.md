# Complete module option reference

Generated from installed Ansible Core 2.20.1 `ansible-doc --json`. Options are not all compatible; use the linked documentation. Secret-bearing options must use approved external secret handling and no-log protection.

## `ansible.builtin.assert`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/assert_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `fail_msg` | str | no | `"not specified"` | `[]` |
| `quiet` | bool | no | `false` | `[]` |
| `success_msg` | str | no | `"not specified"` | `[]` |
| `that` | list | yes | `"not specified"` | `[]` |

## `ansible.builtin.debug`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/debug_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `msg` | str | no | `"Hello world!"` | `[]` |
| `var` | str | no | `"not specified"` | `[]` |
| `verbosity` | int | no | `0` | `[]` |

## `cisco.ios.ios_interfaces`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_interfaces_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `config` | list | no | `"not specified"` | `[]` |
| `config.description` | str | no | `"not specified"` | `[]` |
| `config.duplex` | str | no | `"not specified"` | `["full","half","auto"]` |
| `config.enabled` | bool | no | `"not specified"` | `[]` |
| `config.logging` | dict | no | `"not specified"` | `[]` |
| `config.logging.bundle_status` | bool | no | `"not specified"` | `[]` |
| `config.logging.link_status` | bool | no | `"not specified"` | `[]` |
| `config.logging.nfas_status` | bool | no | `"not specified"` | `[]` |
| `config.logging.spanning_tree` | bool | no | `"not specified"` | `[]` |
| `config.logging.status` | bool | no | `"not specified"` | `[]` |
| `config.logging.subif_link_status` | bool | no | `"not specified"` | `[]` |
| `config.logging.trunk_status` | bool | no | `"not specified"` | `[]` |
| `config.mac_address` | str | no | `"not specified"` | `[]` |
| `config.mode` | str | no | `"not specified"` | `["layer2","layer3"]` |
| `config.mtu` | int | no | `"not specified"` | `[]` |
| `config.name` | str | yes | `"not specified"` | `[]` |
| `config.service_policy` | dict | no | `"not specified"` | `[]` |
| `config.service_policy.input` | str | no | `"not specified"` | `[]` |
| `config.service_policy.output` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options` | dict | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.access_control` | dict | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.access_control.input` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.access_control.output` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.epbr` | dict | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.epbr.input` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.epbr.output` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.nwpi` | dict | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.nwpi.input` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.nwpi.output` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.packet_service` | dict | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.packet_service.input` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.packet_service.output` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.service_chain` | dict | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.service_chain.input` | str | no | `"not specified"` | `[]` |
| `config.service_policy.type_options.service_chain.output` | str | no | `"not specified"` | `[]` |
| `config.snmp` | dict | no | `"not specified"` | `[]` |
| `config.snmp.ifindex` | dict | no | `"not specified"` | `[]` |
| `config.snmp.ifindex.clear` | bool | no | `"not specified"` | `[]` |
| `config.snmp.ifindex.persist` | bool | no | `"not specified"` | `[]` |
| `config.snmp.trap` | dict | no | `"not specified"` | `[]` |
| `config.snmp.trap.ip` | bool | no | `"not specified"` | `[]` |
| `config.snmp.trap.link_status` | bool | no | `"not specified"` | `[]` |
| `config.snmp.trap.mac_notification_added` | bool | no | `"not specified"` | `[]` |
| `config.snmp.trap.mac_notification_removed` | bool | no | `"not specified"` | `[]` |
| `config.speed` | str | no | `"not specified"` | `[]` |
| `config.template` | str | no | `"not specified"` | `[]` |
| `running_config` | str | no | `"not specified"` | `[]` |
| `state` | str | no | `"merged"` | `["merged","replaced","overridden","deleted","rendered","gathered","purged","parsed"]` |
