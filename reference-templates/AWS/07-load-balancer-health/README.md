# AWS Load Balancer Health

Checks target health for one approved target group, not listener/frontend or client reachability.

Default mock mode has two synthetic records and one flagged finding. `ansible-playbook -i localhost, playbook.yml --syntax-check` and default execution are offline. Live read requires approved CLI identity, required read permissions, explicit scope, `mode: read` and typed `confirm_live: true`. Reports sanitized counts; no raw topology or credentials. [Official reference](https://docs.aws.amazon.com/cli/latest/reference/elbv2/describe-target-health.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
