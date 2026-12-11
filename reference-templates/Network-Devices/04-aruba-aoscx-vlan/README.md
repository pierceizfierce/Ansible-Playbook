# Aruba AOS-CX VLAN candidate

Native YAML renders AOS-CX CLI only; no SSH, REST, VLAN membership, trunk changes, SVI or routing. Not ArubaOS-Switch syntax. Validate switch version, current `show vlan`, unused VLAN ID, uplink allowed VLANs and management path. Capture config first. Review in change window, verify VLAN appears and existing services still work. Rollback new VLAN only if unused, or restore original name/config; never delete an existing VLAN that carries traffic. Default render and syntax-check are offline. [AOS-CX CLI guide](https://www.arubanetworks.com/techdocs/AOS-CX/10.09/PDF/cli_10000.pdf).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
