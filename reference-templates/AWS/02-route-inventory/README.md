# AWS â€” Route Inventory

Native YAML playbook using the approved provider CLI and read-only credentials; a default mock run needs no cloud account.

- `ansible-playbook -i localhost, playbook.yml --syntax-check`
- `ansible-playbook -i localhost, playbook.yml`
- Live mode needs `mode=read` and typed YAML/JSON `confirm_live: true`, plus the approved explicit scope. Do not run against production without approval.

Cloud CLI must be installed and authenticated separately. Raw response is suppressed; records may be partial; GCP routes exclude dynamic learned routes. See [official CLI reference](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-route-tables.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed version’s module parameters.
