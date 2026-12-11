# Cisco Ios Interface

Interface description only; verify existing role, LACP, trunk/access, management and administrative state. Rendered output may include module defaults; review every line.

Render-only native Ansible resource module. Install pinned collections `ansible-galaxy collection install -r requirements.yml`. `ansible-playbook -i localhost, playbook.yml --syntax-check` and default run produce candidate config only; no credentials or live connection. Human review required.

## Change plan
Before applying manually: review running config and dependency/management path, record prior state, approved change window and rollback. Validate generated commands against actual software and hardware. Post-change: inspect intended configuration, link/adjacency and management reachability, confirm no unintended changes. Roll back to the captured prior exact config; do not remove unrelated configuration. No automatic saving/commit.

[Official resource-module reference](https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_interfaces_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
