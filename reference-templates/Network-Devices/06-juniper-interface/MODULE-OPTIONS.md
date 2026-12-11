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

## `junipernetworks.junos.junos_interfaces`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/junipernetworks/junos/junos_interfaces_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `config` | list | no | `"not specified"` | `[]` |
| `config.description` | str | no | `"not specified"` | `[]` |
| `config.duplex` | str | no | `"not specified"` | `["automatic","full-duplex","half-duplex"]` |
| `config.enabled` | bool | no | `true` | `[]` |
| `config.hold_time` | dict | no | `"not specified"` | `[]` |
| `config.hold_time.down` | int | no | `"not specified"` | `[]` |
| `config.hold_time.up` | int | no | `"not specified"` | `[]` |
| `config.mtu` | int | no | `"not specified"` | `[]` |
| `config.name` | str | yes | `"not specified"` | `[]` |
| `config.speed` | str | no | `"not specified"` | `[]` |
| `config.units` | list | no | `"not specified"` | `[]` |
| `config.units.description` | str | no | `"not specified"` | `[]` |
| `config.units.name` | int | no | `"not specified"` | `[]` |
| `running_config` | str | no | `"not specified"` | `[]` |
| `state` | str | no | `"merged"` | `["merged","replaced","overridden","deleted","gathered","parsed","rendered"]` |
