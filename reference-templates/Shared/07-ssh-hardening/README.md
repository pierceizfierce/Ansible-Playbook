# Linux SSH hardening (stage only)

Stages a `.conf.staged` file, not an active `.conf`; never reloads or restarts sshd. Debian/Ubuntu with an existing drop-in directory, verified key login and break-glass required. Hosts must be allowlisted, `confirm_live: true`, `approved_key_login_verified: true`, `break_glass_verified: true`, `include_pattern_verified: true`; `mode: check` with `--check` or `mode: apply` after review. Confirm the host's Include pattern does not match `.staged`. Before activation review effective `sshd -T`, validate combined configuration with `sshd -t`, retain current session, test new session, then use approved maintenance window. Rollback: remove only the newly staged/activated file after review and validate/reload; restore access via break-glass if needed. Default render offline. Never set `ANSIBLE_HOST_KEY_CHECKING=False`.

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
