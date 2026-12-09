# Code walkthrough

1. backup.yml connects with verified SSH keys and serially reads running configuration. A fresh run ID and exclusive evidence path protect the prior backup.
2. compare.py normalize() removes narrowly recognized volatile header lines, not real configuration.
3. difflib.SequenceMatcher compares ordered lines. Sorting would hide ACL first-match ordering changes.
4. category() maps changed line occurrences into fixed categories. Raw values never appear in reports; the tool still detects differences in secret lines.
5. main() checks bounded input size, validates full exports and writes a new result with CI exit codes.

## Example investigation
The next hop changed from 192.0.2.2 to 192.0.2.6; an ACL permit/deny ordering also changed. Review ticket authorization, actual destination path and ACL hits before declaring impact. Backup retention, integrity, versioning and restoration are separate approved operational processes.
