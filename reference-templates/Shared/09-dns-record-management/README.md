# DNS record management (RFC 2136)

Native YAML using `community.general.nsupdate`, requires `ansible-galaxy collection install -r requirements.yml` and `dnspython` on controller. Default render with synthetic zone and addresses. Apply may replace an entire A RRset; review existing values, TTL, authoritative scope and rollback before changing; typed `confirm_live: true`, `record_change_reviewed: true`, and `mode: apply` required. TSIG external short-lived/rotated credential `ATLAS_DNS_TSIG` with update policy limited to this record. TSIG authenticates but does not encrypt DNS traffic; use a trusted management path. Validate authoritative and recursive DNS, restore previous values using approved change if needed. [Official module docs](https://docs.ansible.com/projects/ansible/latest/collections/community/general/nsupdate_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
