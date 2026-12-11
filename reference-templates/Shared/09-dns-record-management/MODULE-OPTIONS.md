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

## `community.general.nsupdate`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/community/general/nsupdate_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `key_algorithm` | str | no | `"hmac-md5"` | `["HMAC-MD5.SIG-ALG.REG.INT","hmac-md5","hmac-sha1","hmac-sha224","hmac-sha256","hmac-sha384","hmac-sha512"]` |
| `key_name` | str | no | `"not specified"` | `[]` |
| `key_secret` | str | no | `"not specified"` | `[]` |
| `port` | int | no | `53` | `[]` |
| `protocol` | str | no | `"tcp"` | `["tcp","udp"]` |
| `record` | str | yes | `"not specified"` | `[]` |
| `server` | str | yes | `"not specified"` | `[]` |
| `state` | str | no | `"present"` | `["present","absent"]` |
| `ttl` | int | no | `3600` | `[]` |
| `type` | str | no | `"A"` | `[]` |
| `value` | list | no | `"not specified"` | `[]` |
| `zone` | str | no | `"not specified"` | `[]` |
