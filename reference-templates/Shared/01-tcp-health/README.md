# Tcp Health

Native Ansible YAML template, no cloud dependency. Render by default; explicit approved target and typed `confirm_live: true` required for a network probe.

`ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml` are offline checks. A successful TCP probe is not application health; HTTPS uses certificate validation and checks status 200.

[Official module documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/wait_for_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed version’s module parameters.
