# Ansible Playbook | Network & Infrastructure Automation

## Native Cloud and Kubernetes Automation — Batches 1–6

See the [native automation project catalog](./kubernetes-native) for the new provider/API-backed
automation, including security documentation, scoped permissions, mock tests, and
operator-controlled execution. No infrastructure is deployed automatically.

## Cloud Network Engineering Lab Catalog

Explore [60 new cloud network engineering labs](./cloud-network-labs), organized by
routing, security, operations, hybrid connectivity, AWS, Azure, and GCP.

Each lab has documented thresholds, synthetic pass/fail evidence, and a local
validation workflow. These are offline training exercises; they do not collect
live cloud telemetry or deploy resources. Existing featured projects and learning
examples remain available below.

A collection of Ansible playbooks, Python utilities, and automation
workflows demonstrating network engineering, infrastructure management,
configuration compliance, security auditing, and systems administration.

This repository includes foundational automation examples alongside
more advanced projects focused on enterprise network operations.

## Featured Network Automation Projects

| Project | Description |
|---|---|
| [Network Change Validation](./ansible-network-change-validation) | Pre-change and post-change network state collection, comparison, and validation. |
| [Network Compliance](./ansible-network-compliance) | Automated configuration auditing against defined security and compliance policies. |
| [Configuration Backup & Drift Detection](./ansible-network-config-backup-drift) | Network configuration backups, baseline comparisons, and configuration drift detection. |

Each featured project includes:

- Commented automation scripts and playbooks
- Python-based validation and reporting
- Example inventories and mock data
- Unit tests
- Security documentation
- Technical walkthroughs

## Network Device Automation

Playbooks demonstrating network device configuration and
multi-vendor network automation.

| Playbook | Description |
|---|---|
| [Cisco and Aruba Switch Automation](./basic_cisco_and_aruba_sw_plays.yml) | Multi-vendor switch automation examples. |
| [Cisco Switch Automation](./basic_cisco_sw_plays.yml) | Cisco switch automation examples. |
| [2130 Automation](./basic_2130_plays.yml) | Additional device automation examples. |

## Linux Administration

| Playbook | Description |
|---|---|
| [RHEL 8 Administration](./RHEL8_create_update_plays.yml) | Red Hat Enterprise Linux configuration and update automation. |

## Windows Server Administration

| Playbook | Description |
|---|---|
| [Active Directory Installation](./windows_server_install_active_directory_plays.yml) | Windows Server Active Directory installation automation. |
| [Windows Server Updates](./windows_server_updated_plays.yml) | Windows Server update and maintenance automation. |
| [Windows Update](./windows_update.yml) | Windows operating system patching examples. |

## Web Server Provisioning

Multiple approaches to Apache installation, configuration,
removal, and cross-platform deployment.

| Playbook | Description |
|---|---|
| [Apache Installation](./install_apache.yml) | Basic Apache web server provisioning. |
| [Apache Installation V2](./install_apache2.yml) | Alternative Apache installation workflow. |
| [Apache Installation V3](./install_apache3.yml) | Additional Apache provisioning example. |
| [Multi-OS Apache Installation](./install_apache_multi_os_2_plays.yml) | Apache installation across multiple operating systems using separate plays. |
| [Multi-OS Long Form](./install_apache_multi_os_long_form.yml) | Explicit multi-platform Apache installation workflow. |
| [Multi-OS Short Form](./install_apache_multi_os_shortened.yml) | Condensed multi-platform Apache installation workflow. |
| [Multi-OS Multi-Target](./install_apache_multi_os_multi_target.yml) | Apache provisioning across multiple operating systems and targets. |
| [Apache Removal](./remove_apache.yml) | Automated Apache removal. |

## Package and Infrastructure Management

| Playbook | Description |
|---|---|
| [Multi-OS Package Management](./install_packages_multi_os_multi_target.yml) | Package installation across multiple operating systems and hosts. |
| [Tagged Package Management](./install_packages_multi_os_multi_target_tagged.yml) | Selective package management using Ansible tags. |
| [Terraform Installation](./install_terraform.yml) | Automated installation of Terraform tooling. |
| [File Management](./copy_file.yml) | Automated file distribution to managed systems. |

## Inventory and Configuration Management

Supporting files demonstrate concepts including:

- Ansible inventory management
- Host and group organization
- Variable management
- Ansible configuration
- Multi-host targeting
- File distribution
- Operating system-specific automation

## Technical Skills Demonstrated

### Network Engineering

- Multi-vendor network automation
- Network configuration collection
- Configuration drift detection
- Pre-change and post-change validation
- Network compliance auditing
- Operational troubleshooting

### Infrastructure Automation

- Configuration management
- Linux and Windows Server administration
- Operating system patching
- Active Directory provisioning
- Web server provisioning
- Multi-platform package management
- Infrastructure tooling installation

### Software and Automation Engineering

- Ansible
- Python
- YAML
- JSON
- Git and version control
- Automated unit testing
- Structured reporting
- Error handling
- Inventory and variable management

## Security Practices

Security considerations demonstrated within the repository include:

- Separation of credentials from automation code
- Environment-based credential management
- Least-privilege access principles
- Sensitive file exclusions through .gitignore
- Read-only collection for network diagnostic workflows
- Human-reviewed configuration remediation
- Configuration auditing and compliance validation
- Mock data for demonstrations and testing

## Getting Started

Review each project or playbook before execution.

The featured network automation projects contain individual README
files with detailed instructions, dependencies, configuration
requirements, and testing procedures.

Use a controlled lab environment to understand and validate playbook
behavior before targeting live infrastructure.

## Disclaimer

This repository contains personal lab projects, learning exercises,
and technical demonstrations developed to explore infrastructure
and network automation concepts.

These examples are not represented as validated production deployments.
All automation should be reviewed, tested, and approved before
execution against production infrastructure.

## Automated testing

See [GitHub Actions CI](./CI.md) for the offline validation workflow, local test commands and security scope.

## Native Reference Template Library

Explore the [complete reference-template index](reference-templates/README.md): 60 independent native Ansible YAML templates with commented inputs, synthetic examples, complete resource/module option references, security guidance, and offline validation. These references are separate from the deployable portfolio labs; no live infrastructure is deployed by their default mock/render tests.
