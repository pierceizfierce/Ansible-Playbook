#!/usr/bin/env sh
# Run on an Ansible controller from this project directory.
set -eu
ansible-playbook validate.yml -e @healthy.json
if ansible-playbook validate.yml -e @unhealthy.json; then
    echo 'Unhealthy fixture unexpectedly passed' >&2
    exit 1
fi
if ansible-playbook validate.yml; then
    echo 'Missing evidence unexpectedly passed' >&2
    exit 1
fi
