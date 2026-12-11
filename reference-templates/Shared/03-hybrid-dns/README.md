# Hybrid DNS troubleshooting

Compares an expected IPv4 A answer across two approved resolvers using dig. Default mock addresses and render mode make no queries. Requires `dig` (dnsutils/BIND utilities) on Linux/WSL and an approved source network for live checks. This tests presence of the expected A answer, not exclusivity, CNAME chain security, DNSSEC or TTL behavior. Use `ansible-playbook -i localhost, playbook.yml --syntax-check` and default playbook invocation offline; `mode: read` and typed `confirm_live: true` required for live checks.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
