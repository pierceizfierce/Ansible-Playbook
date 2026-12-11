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

## `vmware.vmware.vm_powerstate`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/vmware/vmware/vm_powerstate_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `datacenter` | str | yes | `"not specified"` | `[]` |
| `folder` | str | no | `"not specified"` | `[]` |
| `folder_paths_are_absolute` | bool | no | `false` | `[]` |
| `force` | bool | no | `false` | `[]` |
| `hostname` | str | no | `"not specified"` | `[]` |
| `moid` | str | no | `"not specified"` | `[]` |
| `name` | str | no | `"not specified"` | `[]` |
| `name_match` | str | no | `"first"` | `["first","last"]` |
| `password` | str | no | `"not specified"` | `[]` |
| `port` | int | no | `443` | `[]` |
| `proxy_host` | str | no | `"not specified"` | `[]` |
| `proxy_port` | int | no | `"not specified"` | `[]` |
| `question_answers` | list | no | `"not specified"` | `[]` |
| `question_answers.question` | str | yes | `"not specified"` | `[]` |
| `question_answers.response` | str | yes | `"not specified"` | `[]` |
| `scheduled_at` | str | no | `"not specified"` | `[]` |
| `scheduled_task_description` | str | no | `"not specified"` | `[]` |
| `scheduled_task_enabled` | bool | no | `true` | `[]` |
| `scheduled_task_name` | str | no | `"not specified"` | `[]` |
| `state` | str | no | `"powered-on"` | `["powered-off","powered-on","reboot-guest","restarted","shutdown-guest","suspended"]` |
| `timeout` | int | no | `3600` | `[]` |
| `use_instance_uuid` | bool | no | `false` | `[]` |
| `username` | str | no | `"not specified"` | `[]` |
| `uuid` | str | no | `"not specified"` | `[]` |
| `validate_certs` | bool | no | `true` | `[]` |
