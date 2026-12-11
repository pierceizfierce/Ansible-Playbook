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

## `ansible.builtin.fail`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/fail_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `msg` | str | no | `"Failed as requested from task"` | `[]` |

## `ansible.builtin.set_fact`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/set_fact_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `cacheable` | bool | no | `false` | `[]` |
| `key_value` | unspecified | yes | `"not specified"` | `[]` |

## `community.vmware.vmware_host_facts`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/community/vmware/vmware_host_facts_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `esxi_hostname` | str | no | `"not specified"` | `[]` |
| `hostname` | str | no | `"not specified"` | `[]` |
| `password` | str | no | `"not specified"` | `[]` |
| `port` | int | no | `443` | `[]` |
| `properties` | list | no | `"not specified"` | `[]` |
| `proxy_host` | str | no | `"not specified"` | `[]` |
| `proxy_port` | int | no | `"not specified"` | `[]` |
| `schema` | str | no | `"summary"` | `["summary","vsphere"]` |
| `show_datacenter` | bool | no | `false` | `[]` |
| `show_tag` | bool | no | `false` | `[]` |
| `username` | str | no | `"not specified"` | `[]` |
| `validate_certs` | bool | no | `true` | `[]` |
