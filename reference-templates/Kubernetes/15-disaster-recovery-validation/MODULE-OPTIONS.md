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

## `ansible.builtin.command`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/command_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `argv` | list | no | `"not specified"` | `[]` |
| `chdir` | path | no | `"not specified"` | `[]` |
| `cmd` | str | no | `"not specified"` | `[]` |
| `creates` | path | no | `"not specified"` | `[]` |
| `expand_argument_vars` | bool | no | `true` | `[]` |
| `free_form` | unspecified | no | `"not specified"` | `[]` |
| `removes` | path | no | `"not specified"` | `[]` |
| `stdin` | str | no | `"not specified"` | `[]` |
| `stdin_add_newline` | bool | no | `true` | `[]` |
| `strip_empty_ends` | bool | no | `true` | `[]` |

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

## `ansible.builtin.include_tasks`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/include_tasks_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `apply` | str | no | `"not specified"` | `[]` |
| `file` | str | no | `"not specified"` | `[]` |
| `free-form` | unspecified | no | `"not specified"` | `[]` |

## `ansible.builtin.set_fact`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/set_fact_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `cacheable` | bool | no | `false` | `[]` |
| `key_value` | unspecified | yes | `"not specified"` | `[]` |
