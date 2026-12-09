# Code walkthrough

1. capture.yml collects authorized IOS-XE show evidence before and after a maintenance window, with a run ID and explicit phase.
2. normalize.py handles known IPv4 BGP summary and IP interface brief formats; route/VPN/probe evidence is provided in a reviewed same-timestamp supplement.
3. validate.py compares both observations with an explicit required-state policy, rather than treating an already-broken baseline as acceptable.
4. Unexpected route changes are separately flagged, including routes outside the required list. An allowed-drift CIDR is not permission to violate desired state.
5. Missing evidence is UNKNOWN, and no apply or rollback action exists.

## Example change gate
The pre-check is healthy; the post-check reports BGP down, unexpected next hop and application probe failure. Stop further changes, investigate adjacency/route evidence, validate business impact and execute the reviewed rollback only through the authorized process. Route and tunnel outputs require platform-specific normalization.
