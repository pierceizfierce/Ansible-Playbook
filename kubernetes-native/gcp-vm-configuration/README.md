# GCP VM Configuration Management

Configure approved Debian/Ubuntu GCP VM with distro diagnostic packages and report guest-agent service presence without restarting or managing it. Use private IP/OS Login, authorized SSH credentials and existing systemd host. Example: `ansible-playbook -i gcp-vm-configuration/inventory.example.yml gcp-vm-configuration/configure.yml`. No project credential configuration or broad upgrades.
