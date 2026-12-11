# GCP Iam Audit

Flags basic Owner/Editor bindings on one project; does not evaluate inherited organization/folder policies, custom roles, IAM Conditions or effective access.

Native YAML defaults to two synthetic records with one flagged finding. Use `ansible-playbook -i localhost, playbook.yml --syntax-check` then default playbook execution. Live `mode: read` requires typed `confirm_live: true`, explicit scope, appropriate CLI and least-privilege read credentials. Raw principal/member names and grants are suppressed. AWS COTS result bounded to 100 policies; scope may be partial. [Official reference](https://cloud.google.com/sdk/gcloud/reference/projects/get-iam-policy).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
