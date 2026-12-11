# GCP Load Balancer Health

Checks returned backend statuses for one regional service. Absent health results are inconclusive; separate frontend and routing validation required.

Default mock mode has two synthetic records and one flagged finding. `ansible-playbook -i localhost, playbook.yml --syntax-check` and default execution are offline. Live read requires approved CLI identity, required read permissions, explicit scope, `mode: read` and typed `confirm_live: true`. Reports sanitized counts; no raw topology or credentials. [Official reference](https://cloud.google.com/sdk/gcloud/reference/compute/backend-services/get-health).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
