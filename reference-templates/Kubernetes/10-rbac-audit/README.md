# Kubernetes Rbac Audit

Flags namespace RoleBindings referring to built-in elevated ClusterRoles; not cluster-wide bindings, custom roles, or effective authorization.

Native YAML defaults to two synthetic records with one flagged finding. Use `ansible-playbook -i localhost, playbook.yml --syntax-check` then default playbook execution. Live `mode: read` requires typed `confirm_live: true`, explicit scope, appropriate CLI and least-privilege read credentials. Raw principal/member names and grants are suppressed. AWS COTS result bounded to 100 policies; scope may be partial. [Official reference](https://kubernetes.io/docs/reference/access-authn-authz/rbac/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
