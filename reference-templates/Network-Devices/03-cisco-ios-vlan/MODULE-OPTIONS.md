# Complete module option reference

Generated from installed Ansible Core 2.20.1 `ansible-doc --json`. Options are not all compatible; use the linked documentation. Secret-bearing options must use approved external secret handling and no-log protection.

The vendor module section below is for reference only; this playbook does not invoke it or contact a device.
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

## `ansible.builtin.set_fact`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/set_fact_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `cacheable` | bool | no | `false` | `[]` |
| `key_value` | unspecified | yes | `"not specified"` | `[]` |

## `cisco.ios.ios_vlans`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_vlans_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `config` | list | no | `"not specified"` | `[]` |
| `config.member` | dict | no | `"not specified"` | `[]` |
| `config.member.evi` | int | no | `"not specified"` | `[]` |
| `config.member.vni` | int | yes | `"not specified"` | `[]` |
| `config.mtu` | int | no | `"not specified"` | `[]` |
| `config.name` | str | no | `"not specified"` | `[]` |
| `config.private_vlan` | dict | no | `"not specified"` | `[]` |
| `config.private_vlan.associated` | list | no | `"not specified"` | `[]` |
| `config.private_vlan.type` | str | no | `"not specified"` | `["primary","isolated","community"]` |
| `config.remote_span` | bool | no | `"not specified"` | `[]` |
| `config.shutdown` | str | no | `"not specified"` | `["enabled","disabled"]` |
| `config.state` | str | no | `"not specified"` | `["active","suspend"]` |
| `config.vlan_id` | int | yes | `"not specified"` | `[]` |
| `running_config` | str | no | `"not specified"` | `[]` |
| `state` | str | no | `"merged"` | `["merged","replaced","overridden","deleted","rendered","gathered","purged","parsed"]` |
