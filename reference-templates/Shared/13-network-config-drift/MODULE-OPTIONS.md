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

## `ansible.builtin.slurp`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/slurp_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `src` | path | yes | `"not specified"` | `[]` |

## `ansible.builtin.stat`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/stat_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `checksum_algorithm` | str | no | `"sha1"` | `["md5","sha1","sha224","sha256","sha384","sha512"]` |
| `follow` | bool | no | `false` | `[]` |
| `get_attributes` | bool | no | `true` | `[]` |
| `get_checksum` | bool | no | `true` | `[]` |
| `get_mime` | bool | no | `true` | `[]` |
| `get_selinux_context` | bool | no | `false` | `[]` |
| `path` | path | yes | `"not specified"` | `[]` |
