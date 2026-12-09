# Network Configuration Backup and Drift Detection
Ansible IOS/IOS-XE running-config collection and offline Python order-preserving drift review. Mock router 192.0.2.21; demo route changes from 192.0.2.2 to 192.0.2.6 and ACL order changes. `python compare.py --demo`; `python -m unittest discover -s tests -v`. Review private originals; report shows counts/categories, never raw lines.
## Collection
On supported Linux/WSL controller install ansible-core and collections, verify SSH host keys and restricted read-only command authorization. Syntax check backup.yml. Use private approved inventory, distinct backup_id (e.g. atlas-20261209-pre), approved_backup=true and limit. The playbook stores controller copies with no_log and private modes, refusing overwrites. It does not restore or run writes. Validate full exports; raw configuration may include secrets.
## Compare
`python compare.py --before private/atlas-pre/atlas-core.cfg --after private/atlas-post/atlas-core.cfg --output report.json`. 0 no drift, 1 divergence, 2 unknown/error. SequenceMatcher retains order unlike set comparison; categories are heuristic, not semantic diff. Nonvolatile changes aren't silently ignored. No automatic rollback. Ansible live/syntax checks not executed locally.
Reference [IOS command](https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/ios_command_module.html).

## Example controller invocation (authorized lab only)
ansible-playbook -i private/atlas-inventory.yml backup.yml --limit atlas-core -e approved_backup=true -e backup_id=atlas-20261209-pre

Use a different run ID for post-change evidence. Verify SSH host keys and approved command access first.
