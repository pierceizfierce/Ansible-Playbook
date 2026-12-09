# Code walkthrough

1. inventory.example.yml gives the controller a fictional router and identifies Cisco IOS as the network operating system. network_cli uses SSH, not HTTP.
2. collect.yml first checks explicit approval and trusted host-key settings. Its only device command is show running-config. The protected controller directory, existing-file check and no_log reduce accidental exposure.
3. audit.py parse() separates global configuration statements from VTY subcommands. It requires a hostname and end marker; a partial export cannot be called compliant.
4. audit() compares approved NTP/syslog hosts, AAA and SSH settings, SNMPv3 group and every observed VTY block.
5. main() writes only control outcomes and uses exit codes for an automation gate.

## Example investigation
The second VTY range has transport input all and no ACL. Determine which VTY lines exist on the actual model, whether approved remote access and break-glass access work, and whether the reference ACL actually matches the management subnet. Missing syslog must be investigated separately. Do not deploy changes merely because a regex failed.
