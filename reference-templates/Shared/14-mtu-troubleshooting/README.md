# Path MTU troubleshooting

Linux iputils ping with DF, IPv4 payload + 28-byte IP/ICMP headers. Max 1472-byte payload, two probes per size. ICMP filtering or loss may resemble MTU failure; do not infer MTU from silence, do not change MTU automatically. Requires operator-approved target and source network.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
