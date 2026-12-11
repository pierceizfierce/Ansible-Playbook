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

## `ansible.builtin.copy`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/copy_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `attributes` | str | no | `"not specified"` | `[]` |
| `backup` | bool | no | `false` | `[]` |
| `checksum` | str | no | `"not specified"` | `[]` |
| `content` | str | no | `"not specified"` | `[]` |
| `decrypt` | bool | no | `true` | `[]` |
| `dest` | path | yes | `"not specified"` | `[]` |
| `directory_mode` | raw | no | `"not specified"` | `[]` |
| `follow` | bool | no | `false` | `[]` |
| `force` | bool | no | `true` | `[]` |
| `group` | str | no | `"not specified"` | `[]` |
| `local_follow` | bool | no | `"not specified"` | `[]` |
| `mode` | raw | no | `"not specified"` | `[]` |
| `owner` | str | no | `"not specified"` | `[]` |
| `remote_src` | bool | no | `false` | `[]` |
| `selevel` | str | no | `"not specified"` | `[]` |
| `serole` | str | no | `"not specified"` | `[]` |
| `setype` | str | no | `"not specified"` | `[]` |
| `seuser` | str | no | `"not specified"` | `[]` |
| `src` | path | no | `"not specified"` | `[]` |
| `unsafe_writes` | bool | no | `false` | `[]` |
| `validate` | str | no | `"not specified"` | `[]` |

## `ansible.builtin.debug`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/debug_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `msg` | str | no | `"Hello world!"` | `[]` |
| `var` | str | no | `"not specified"` | `[]` |
| `verbosity` | int | no | `0` | `[]` |

## `ansible.builtin.meta`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/meta_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `free_form` | unspecified | yes | `"not specified"` | `["clear_facts","clear_host_errors","end_host","end_play","flush_handlers","noop","refresh_inventory","reset_connection","end_batch","end_role"]` |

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

## `ansible.builtin.tempfile`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/tempfile_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `path` | path | no | `"not specified"` | `[]` |
| `prefix` | str | no | `"ansible."` | `[]` |
| `state` | str | no | `"file"` | `["directory","file"]` |
| `suffix` | str | no | `""` | `[]` |

## `cisco.ios.ios_command`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_command_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `commands` | list | yes | `"not specified"` | `[]` |
| `interval` | int | no | `1` | `[]` |
| `match` | str | no | `"all"` | `["any","all"]` |
| `retries` | int | no | `9` | `[]` |
| `wait_for` | list | no | `"not specified"` | `[]` |
