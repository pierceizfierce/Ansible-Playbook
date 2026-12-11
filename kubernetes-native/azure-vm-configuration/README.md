# Azure VM Configuration Management

Configures a dedicated Ubuntu/Debian Azure VM through approved private SSH access. Installs iproute2, dnsutils, jq, CA certificates from distro repositories, creates nonsecret local metadata. No broad upgrades or credentials. Target requires Python and python3-apt; use private IP from Terraform output and verified host key. Example: `ansible-playbook -i azure-vm-configuration/inventory.example.yml azure-vm-configuration/configure.yml`.
