# Azure Rbac Audit

Flags selected high-privilege roles in explicit resource-group scope and inherited assignments. Does not evaluate custom roles, conditional grants, PIM eligibility or effective group permissions.

Native YAML defaults to two synthetic records with one flagged finding. Use `ansible-playbook -i localhost, playbook.yml --syntax-check` then default playbook execution. Live `mode: read` requires typed `confirm_live: true`, explicit scope, appropriate CLI and least-privilege read credentials. Raw principal/member names and grants are suppressed. AWS COTS result bounded to 100 policies; scope may be partial. [Official reference](https://learn.microsoft.com/en-us/cli/azure/role/assignment).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
