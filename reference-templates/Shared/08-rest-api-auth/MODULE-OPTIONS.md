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

## `ansible.builtin.uri`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/uri_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `attributes` | str | no | `"not specified"` | `[]` |
| `body` | raw | no | `"not specified"` | `[]` |
| `body_format` | str | no | `"raw"` | `["form-urlencoded","json","raw","form-multipart"]` |
| `ca_path` | path | no | `"not specified"` | `[]` |
| `ciphers` | list | no | `"not specified"` | `[]` |
| `client_cert` | path | no | `"not specified"` | `[]` |
| `client_key` | path | no | `"not specified"` | `[]` |
| `creates` | path | no | `"not specified"` | `[]` |
| `decompress` | bool | no | `true` | `[]` |
| `dest` | path | no | `"not specified"` | `[]` |
| `follow_redirects` | str | no | `"safe"` | `{"all":"Will follow all redirects.","no":"(DEPRECATED, removed in 2.22) alias of V(none).","none":"Will not follow any redirects.","safe":"Only redirects doing GET or HEAD requests will be followed.","urllib2":"Defer to urllib2 behavior (As of writing this follows HTTP redirects).","yes":"(DEPRECATED, removed in 2.22) alias of V(all)."}` |
| `force` | bool | no | `false` | `[]` |
| `force_basic_auth` | bool | no | `false` | `[]` |
| `group` | str | no | `"not specified"` | `[]` |
| `headers` | dict | no | `{}` | `[]` |
| `http_agent` | str | no | `"ansible-httpget"` | `[]` |
| `method` | str | no | `"GET"` | `[]` |
| `mode` | raw | no | `"not specified"` | `[]` |
| `owner` | str | no | `"not specified"` | `[]` |
| `remote_src` | bool | no | `false` | `[]` |
| `removes` | path | no | `"not specified"` | `[]` |
| `return_content` | bool | no | `false` | `[]` |
| `selevel` | str | no | `"not specified"` | `[]` |
| `serole` | str | no | `"not specified"` | `[]` |
| `setype` | str | no | `"not specified"` | `[]` |
| `seuser` | str | no | `"not specified"` | `[]` |
| `src` | path | no | `"not specified"` | `[]` |
| `status_code` | list | no | `[200]` | `[]` |
| `timeout` | int | no | `30` | `[]` |
| `unix_socket` | path | no | `"not specified"` | `[]` |
| `unredirected_headers` | list | no | `[]` | `[]` |
| `unsafe_writes` | bool | no | `false` | `[]` |
| `url` | str | yes | `"not specified"` | `[]` |
| `url_password` | str | no | `"not specified"` | `[]` |
| `url_username` | str | no | `"not specified"` | `[]` |
| `use_gssapi` | bool | no | `false` | `[]` |
| `use_netrc` | bool | no | `true` | `[]` |
| `use_proxy` | bool | no | `true` | `[]` |
| `validate_certs` | bool | no | `true` | `[]` |
