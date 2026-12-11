# REST API authentication template

Read-only HTTPS request with scoped short-lived bearer token from an approved secret manager/environment. Never store real tokens in YAML, CLI arguments or Git. Default render sends nothing. Use `mode: read`, typed `confirm_live: true`, approved host/path and `ATLAS_API_TOKEN` via secure external provisioning. TLS validation enabled; redirects disabled; response and token suppressed. Only use authorized API resources. [Official uri module](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/uri_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
