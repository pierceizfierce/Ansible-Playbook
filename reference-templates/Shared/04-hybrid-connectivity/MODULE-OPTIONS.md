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

## `ansible.builtin.wait_for`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/wait_for_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `active_connection_states` | list | no | `["ESTABLISHED","FIN_WAIT1","FIN_WAIT2","SYN_RECV","SYN_SENT","TIME_WAIT"]` | `[]` |
| `connect_timeout` | int | no | `5` | `[]` |
| `delay` | int | no | `0` | `[]` |
| `exclude_hosts` | list | no | `"not specified"` | `[]` |
| `host` | str | no | `"127.0.0.1"` | `[]` |
| `msg` | str | no | `"not specified"` | `[]` |
| `path` | path | no | `"not specified"` | `[]` |
| `port` | int | no | `"not specified"` | `[]` |
| `search_regex` | str | no | `"not specified"` | `[]` |
| `sleep` | int | no | `1` | `[]` |
| `state` | str | no | `"started"` | `["absent","drained","present","started","stopped"]` |
| `timeout` | int | no | `300` | `[]` |
