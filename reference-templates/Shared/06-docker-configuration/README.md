# Docker configuration baseline

Stages a log-rotation configuration on already provisioned Debian-family Docker hosts with `/etc/docker` present and no existing daemon.json. Does not install Docker, overwrite configuration, start, or restart the service. `dockerd --validate` checks syntax before writing, but systemd flag conflicts require operator review before activation. Follow a maintenance window and remove the staged file only if it was newly created and unused, then validate before restart. Existing configuration requires a separate merge. Offline syntax and render use `ansible-playbook -i localhost, playbook.yml`. Live check/apply requires explicit approved_hosts, `confirm_live: true` and `mode: check` (`--check`) or `mode: apply`.

[Docker daemon configuration](https://docs.docker.com/reference/cli/dockerd/).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
