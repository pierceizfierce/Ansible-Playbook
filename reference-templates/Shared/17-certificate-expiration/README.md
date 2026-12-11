# Certificate expiration monitoring

OpenSSL s_client with CA and hostname verification; x509 -checkend evaluates leaf expiration. Use approved DNS hostname and trusted CA (install organization CA separately). Expired/untrusted certificates cause read failure, not a healthy result. Does not inspect every chain certificate or revocation.

Offline: `ansible-playbook -i localhost, playbook.yml --syntax-check` and `ansible-playbook -i localhost, playbook.yml`. Default mode makes no live call. Live read requires explicit approved scope, credentials and typed `confirm_live: true`, `mode: read`. No automatic remediation.

[Official reference](https://docs.openssl.org/master/man1/openssl-s_client/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
