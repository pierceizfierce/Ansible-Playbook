# AWS Iam Audit

Checks attached AWS managed policies on one explicit role; does not evaluate inline/custom policies, trust, SCPs, permission boundaries or effective permissions.

Native YAML defaults to two synthetic records with one flagged finding. Use `ansible-playbook -i localhost, playbook.yml --syntax-check` then default playbook execution. Live `mode: read` requires typed `confirm_live: true`, explicit scope, appropriate CLI and least-privilege read credentials. Raw principal/member names and grants are suppressed. AWS query result bounded to 100 policies; scope may be partial. [Official reference](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-role-policies.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
