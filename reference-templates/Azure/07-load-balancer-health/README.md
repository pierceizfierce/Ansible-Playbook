# Azure Load Balancer Health

Standard Azure Load Balancer health-probe availability samples over one hour; values under 100% or missing flag attention. Not per-member health or a full availability guarantee.

Default mock mode has two synthetic records and one flagged finding. `ansible-playbook -i localhost, playbook.yml --syntax-check` and default execution are offline. Live read requires approved CLI identity, required read permissions, explicit scope, `mode: read` and typed `confirm_live: true`. Reports sanitized counts; no raw topology or credentials. [Official reference](https://learn.microsoft.com/en-us/cli/azure/monitor/metrics).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
