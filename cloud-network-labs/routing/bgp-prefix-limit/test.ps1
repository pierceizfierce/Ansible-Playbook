# Run from this directory on a host with Ansible installed.
ansible-playbook validate.yml -e "@healthy.json"
if ($LASTEXITCODE -ne 0) { throw "Healthy fixture failed" }
ansible-playbook validate.yml -e "@unhealthy.json"
if ($LASTEXITCODE -eq 0) { throw "Unhealthy fixture unexpectedly passed" }

