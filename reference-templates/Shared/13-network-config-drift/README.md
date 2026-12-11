# Network configuration drift detection

Compares ordered local snapshots (normalizes CRLF to LF only). Detects changed ACL line ordering without leaking config or hashes. Default mock shows order drift. Live read is on controller only, explicit owned 0700 Linux private dir outside Git, regular owned 0600 files <= 1 MiB, `mode: read`, typed `confirm_live: true`. Verify directory ancestors and encrypted storage. No device connection or automatic remediation. Noise from timestamps/comments may require human-reviewed platform normalization; do not sort configuration lines. Review semantic diffs privately and apply approved rollback separately.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
