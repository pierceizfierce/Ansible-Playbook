# Automated Network Change Validation
Ansible collection plus Python pre/post verification for approved network changes. Mock IOS-XE peer 192.0.2.2, route 10.30.0.0/16 and VPN atlas-branch. `python validate.py --demo`; offline tests require Python 3.11+ only.
## Workflow
Capture pre and post with capture.yml on a supported controller using private inventory, host key verification, read-only commands, explicit run_id/phase/approved_capture. Validate command support for IOS-XE and the privilege role (VPN show command is conditional on platform). Raw JSON is protected; Ansible not executed here. normalize.py offers functions for conventional IPv4 BGP and IP interface brief output. Route and VPN normalization and independently authorized probe observations require manual review/export into the supplied normalized schema; do not infer a pass from unparsed output. Use per-device snapshots with the same identity. Compare via python validate.py --before ... --after ... --policy ... (see examples). No change or rollback is performed.
## Interpretation
Expected policy requires BGP established, interfaces up, exact routes, VPN up and probe pass; missing evidence UNKNOWN. Unexpected route drift blocked unless explicitly approved by CIDR; allowed change list does not override required-state mismatch. A baseline already failing yields WARN. Exit 0 pass, 1 deviation, 2 unknown/error. Revert approved delta only after human review. Reference [IOS command](https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_command_module.html).

## Adapter demo
python normalize.py --capture examples/raw-pre.json --supplement examples/supplement-pre.json --output normalized-pre.json

The adapter requires matching timestamps and a complete four-command capture; supplemental route, VPN and probe evidence remains human-normalized because the raw formats vary across releases and device types.

## Example controller invocation (authorized lab only)
ansible-playbook -i private/atlas-inventory.yml capture.yml --limit atlas-edge -e approved_capture=true -e run_id=atlas-maintenance-01 -e phase=pre

Repeat with phase=post only after the separately approved change. Validate actual IOS-XE output, device/time alignment and supplemental probe evidence.
