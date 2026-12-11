# Complete module option reference

Generated from installed Ansible Core 2.20.1 `ansible-doc --json`. Options are not all compatible; use the linked documentation. Secret-bearing options must use approved external secret handling and no-log protection.

## `ansible.builtin.apt`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/apt_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `allow_change_held_packages` | bool | no | `"no"` | `[]` |
| `allow_downgrade` | bool | no | `"no"` | `[]` |
| `allow_unauthenticated` | bool | no | `"no"` | `[]` |
| `auto_install_module_deps` | bool | no | `true` | `[]` |
| `autoclean` | bool | no | `"no"` | `[]` |
| `autoremove` | bool | no | `"no"` | `[]` |
| `cache_valid_time` | int | no | `0` | `[]` |
| `clean` | bool | no | `"no"` | `[]` |
| `deb` | path | no | `"not specified"` | `[]` |
| `default_release` | str | no | `"not specified"` | `[]` |
| `dpkg_options` | str | no | `"force-confdef,force-confold"` | `[]` |
| `fail_on_autoremove` | bool | no | `"no"` | `[]` |
| `force` | bool | no | `"no"` | `[]` |
| `force_apt_get` | bool | no | `"no"` | `[]` |
| `install_recommends` | bool | no | `"not specified"` | `[]` |
| `lock_timeout` | int | no | `60` | `[]` |
| `name` | list | no | `"not specified"` | `[]` |
| `only_upgrade` | bool | no | `"no"` | `[]` |
| `policy_rc_d` | int | no | `null` | `[]` |
| `purge` | bool | no | `"no"` | `[]` |
| `state` | str | no | `"present"` | `["absent","build-dep","latest","present","fixed"]` |
| `update_cache` | bool | no | `"not specified"` | `[]` |
| `update_cache_retries` | int | no | `5` | `[]` |
| `update_cache_retry_max_delay` | int | no | `12` | `[]` |
| `upgrade` | str | no | `"no"` | `["dist","full","no","safe","yes"]` |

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

## `ansible.builtin.meta`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/meta_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `free_form` | unspecified | yes | `"not specified"` | `["clear_facts","clear_host_errors","end_host","end_play","flush_handlers","noop","refresh_inventory","reset_connection","end_batch","end_role"]` |

## `ansible.builtin.setup`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/setup_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `fact_path` | path | no | `"/etc/ansible/facts.d"` | `[]` |
| `filter` | list | no | `[]` | `[]` |
| `gather_subset` | list | no | `"all"` | `[]` |
| `gather_timeout` | int | no | `10` | `[]` |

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
