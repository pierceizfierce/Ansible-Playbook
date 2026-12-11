# Complete module option reference

Generated from installed Ansible Core 2.20.1 `ansible-doc --json`. Options are not all compatible; use the linked documentation. Secret-bearing options must use approved external secret handling and no-log protection.

The vendor module section below is for reference only; this playbook does not invoke it or contact a device.
## `ansible.builtin.assert`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/assert_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `fail_msg` | str | no | `"not specified"` | `[]` |
| `quiet` | bool | no | `false` | `[]` |
| `success_msg` | str | no | `"not specified"` | `[]` |
| `that` | list | yes | `"not specified"` | `[]` |

## `ansible.builtin.debug`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/debug_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `msg` | str | no | `"Hello world!"` | `[]` |
| `var` | str | no | `"not specified"` | `[]` |
| `verbosity` | int | no | `0` | `[]` |

## `ansible.builtin.set_fact`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/set_fact_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `cacheable` | bool | no | `false` | `[]` |
| `key_value` | unspecified | yes | `"not specified"` | `[]` |

## `fortinet.fortios.fortios_firewall_policy`

[Official documentation](https://docs.ansible.com/projects/ansible/latest/collections/fortinet/fortios/fortios_firewall_policy_module.html)

| Option | Type | Required | Default | Choices |
|---|---|---|---|---|
| `access_token` | str | no | `"not specified"` | `[]` |
| `action` | str | no | `"not specified"` | `["move"]` |
| `after` | str | no | `"not specified"` | `[]` |
| `before` | str | no | `"not specified"` | `[]` |
| `enable_log` | bool | no | `false` | `[]` |
| `firewall_policy` | dict | no | `null` | `[]` |
| `firewall_policy.action` | str | no | `"not specified"` | `["accept","deny","ipsec"]` |
| `firewall_policy.anti_replay` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.app_category` | list | no | `"not specified"` | `[]` |
| `firewall_policy.app_category.id` | int | yes | `"not specified"` | `[]` |
| `firewall_policy.app_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.app_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.app_monitor` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.application` | list | no | `"not specified"` | `[]` |
| `firewall_policy.application.id` | int | yes | `"not specified"` | `[]` |
| `firewall_policy.application_list` | str | no | `"not specified"` | `[]` |
| `firewall_policy.auth_cert` | str | no | `"not specified"` | `[]` |
| `firewall_policy.auth_path` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.auth_redirect_addr` | str | no | `"not specified"` | `[]` |
| `firewall_policy.auto_asic_offload` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.av_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.block_notification` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.captive_portal_exempt` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.capture_packet` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.casb_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.cifs_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.comments` | str | no | `"not specified"` | `[]` |
| `firewall_policy.custom_log_fields` | list | no | `"not specified"` | `[]` |
| `firewall_policy.custom_log_fields.field_id` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.decrypted_traffic_mirror` | str | no | `"not specified"` | `[]` |
| `firewall_policy.delay_tcp_npu_session` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.devices` | list | no | `"not specified"` | `[]` |
| `firewall_policy.devices.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.diameter_filter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.diffserv_copy` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.diffserv_forward` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.diffserv_reverse` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.diffservcode_forward` | str | no | `"not specified"` | `[]` |
| `firewall_policy.diffservcode_rev` | str | no | `"not specified"` | `[]` |
| `firewall_policy.disclaimer` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.dlp_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.dlp_sensor` | str | no | `"not specified"` | `[]` |
| `firewall_policy.dnsfilter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.dscp_match` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.dscp_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.dscp_value` | str | no | `"not specified"` | `[]` |
| `firewall_policy.dsri` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.dstaddr` | list | no | `"not specified"` | `[]` |
| `firewall_policy.dstaddr.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.dstaddr6` | list | no | `"not specified"` | `[]` |
| `firewall_policy.dstaddr6.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.dstaddr6_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.dstaddr_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.dstintf` | list | no | `"not specified"` | `[]` |
| `firewall_policy.dstintf.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.dynamic_shaping` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.email_collect` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.emailfilter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.fec` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.file_filter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.firewall_session_dirty` | str | no | `"not specified"` | `["check-all","check-new"]` |
| `firewall_policy.fixedport` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.fsso` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.fsso_agent_for_ntlm` | str | no | `"not specified"` | `[]` |
| `firewall_policy.fsso_groups` | list | no | `"not specified"` | `[]` |
| `firewall_policy.fsso_groups.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.geoip_anycast` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.geoip_match` | str | no | `"not specified"` | `["physical-location","registered-location"]` |
| `firewall_policy.global_label` | str | no | `"not specified"` | `[]` |
| `firewall_policy.groups` | list | no | `"not specified"` | `[]` |
| `firewall_policy.groups.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.gtp_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.http_policy_redirect` | str | no | `"not specified"` | `["enable","disable","legacy"]` |
| `firewall_policy.icap_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.identity_based_route` | str | no | `"not specified"` | `[]` |
| `firewall_policy.inbound` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.inspection_mode` | str | no | `"not specified"` | `["proxy","flow"]` |
| `firewall_policy.internet_service` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.internet_service6` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.internet_service6_custom` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_custom.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_custom_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_custom_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_fortiguard` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_fortiguard.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_name` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_name.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.internet_service6_src` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.internet_service6_src_custom` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_custom.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_custom_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_custom_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_fortiguard` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_fortiguard.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_name` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_name.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service6_src_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.internet_service_custom` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_custom.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_custom_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_custom_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_fortiguard` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_fortiguard.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_id` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_id.id` | int | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_name` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_name.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.internet_service_src` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.internet_service_src_custom` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_custom.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_custom_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_custom_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_fortiguard` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_fortiguard.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_group` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_group.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_id` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_id.id` | int | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_name` | list | no | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_name.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.internet_service_src_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ippool` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ips_sensor` | str | no | `"not specified"` | `[]` |
| `firewall_policy.ips_voip_filter` | str | no | `"not specified"` | `[]` |
| `firewall_policy.label` | str | no | `"not specified"` | `[]` |
| `firewall_policy.learning_mode` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.log_http_transaction` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.logtraffic` | str | no | `"not specified"` | `["all","utm","disable"]` |
| `firewall_policy.logtraffic_start` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.match_vip` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.match_vip_only` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.mms_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.name` | str | no | `"not specified"` | `[]` |
| `firewall_policy.nat` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.nat46` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.nat64` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.natinbound` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.natip` | str | no | `"not specified"` | `[]` |
| `firewall_policy.natoutbound` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.network_service_dynamic` | list | no | `"not specified"` | `[]` |
| `firewall_policy.network_service_dynamic.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.network_service_src_dynamic` | list | no | `"not specified"` | `[]` |
| `firewall_policy.network_service_src_dynamic.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.np_acceleration` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ntlm` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ntlm_enabled_browsers` | list | no | `"not specified"` | `[]` |
| `firewall_policy.ntlm_enabled_browsers.user_agent_string` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.ntlm_guest` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.outbound` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.passive_wan_health_measurement` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.pcp_inbound` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.pcp_outbound` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.pcp_poolname` | list | no | `"not specified"` | `[]` |
| `firewall_policy.pcp_poolname.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.per_ip_shaper` | str | no | `"not specified"` | `[]` |
| `firewall_policy.permit_any_host` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.permit_stun_host` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.pfcp_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.policy_expiry` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.policy_expiry_date` | str | no | `"not specified"` | `[]` |
| `firewall_policy.policy_expiry_date_utc` | str | no | `"not specified"` | `[]` |
| `firewall_policy.policyid` | int | yes | `"not specified"` | `[]` |
| `firewall_policy.poolname` | list | no | `"not specified"` | `[]` |
| `firewall_policy.poolname.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.poolname6` | list | no | `"not specified"` | `[]` |
| `firewall_policy.poolname6.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.port_preserve` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.port_random` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.profile_group` | str | no | `"not specified"` | `[]` |
| `firewall_policy.profile_protocol_options` | str | no | `"not specified"` | `[]` |
| `firewall_policy.profile_type` | str | no | `"not specified"` | `["single","group"]` |
| `firewall_policy.radius_ip_auth_bypass` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.radius_mac_auth_bypass` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.redirect_url` | str | no | `"not specified"` | `[]` |
| `firewall_policy.replacemsg_override_group` | str | no | `"not specified"` | `[]` |
| `firewall_policy.reputation_direction` | str | no | `"not specified"` | `["source","destination"]` |
| `firewall_policy.reputation_direction6` | str | no | `"not specified"` | `["source","destination"]` |
| `firewall_policy.reputation_minimum` | int | no | `"not specified"` | `[]` |
| `firewall_policy.reputation_minimum6` | int | no | `"not specified"` | `[]` |
| `firewall_policy.rsso` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.rtp_addr` | list | no | `"not specified"` | `[]` |
| `firewall_policy.rtp_addr.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.rtp_nat` | str | no | `"not specified"` | `["disable","enable"]` |
| `firewall_policy.saml_server` | str | no | `"not specified"` | `[]` |
| `firewall_policy.scan_botnet_connections` | str | no | `"not specified"` | `["disable","block","monitor"]` |
| `firewall_policy.schedule` | str | no | `"not specified"` | `[]` |
| `firewall_policy.schedule_timeout` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.scim` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.scim_groups` | list | no | `"not specified"` | `[]` |
| `firewall_policy.scim_groups.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.scim_users` | list | no | `"not specified"` | `[]` |
| `firewall_policy.scim_users.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.sctp_filter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.send_deny_packet` | str | no | `"not specified"` | `["disable","enable"]` |
| `firewall_policy.service` | list | no | `"not specified"` | `[]` |
| `firewall_policy.service.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.service_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.session_ttl` | str | no | `"not specified"` | `[]` |
| `firewall_policy.sgt` | list | no | `"not specified"` | `[]` |
| `firewall_policy.sgt.id` | int | yes | `"not specified"` | `[]` |
| `firewall_policy.sgt_check` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.spamfilter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.src_vendor_mac` | list | no | `"not specified"` | `[]` |
| `firewall_policy.src_vendor_mac.id` | int | yes | `"not specified"` | `[]` |
| `firewall_policy.srcaddr` | list | no | `"not specified"` | `[]` |
| `firewall_policy.srcaddr.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.srcaddr6` | list | no | `"not specified"` | `[]` |
| `firewall_policy.srcaddr6.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.srcaddr6_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.srcaddr_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.srcintf` | list | no | `"not specified"` | `[]` |
| `firewall_policy.srcintf.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.ssh_filter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.ssh_policy_redirect` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ssl_mirror` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ssl_mirror_intf` | list | no | `"not specified"` | `[]` |
| `firewall_policy.ssl_mirror_intf.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.ssl_ssh_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.status` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.tcp_mss_receiver` | int | no | `"not specified"` | `[]` |
| `firewall_policy.tcp_mss_sender` | int | no | `"not specified"` | `[]` |
| `firewall_policy.tcp_session_without_syn` | str | no | `"not specified"` | `["all","data-only","disable"]` |
| `firewall_policy.telemetry_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.timeout_send_rst` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.tos` | str | no | `"not specified"` | `[]` |
| `firewall_policy.tos_mask` | str | no | `"not specified"` | `[]` |
| `firewall_policy.tos_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.traffic_shaper` | str | no | `"not specified"` | `[]` |
| `firewall_policy.traffic_shaper_reverse` | str | no | `"not specified"` | `[]` |
| `firewall_policy.url_category` | list | no | `"not specified"` | `[]` |
| `firewall_policy.url_category.id` | int | yes | `"not specified"` | `[]` |
| `firewall_policy.users` | list | no | `"not specified"` | `[]` |
| `firewall_policy.users.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.utm_status` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.uuid` | str | no | `"not specified"` | `[]` |
| `firewall_policy.videofilter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.virtual_patch_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.vlan_cos_fwd` | int | no | `"not specified"` | `[]` |
| `firewall_policy.vlan_cos_rev` | int | no | `"not specified"` | `[]` |
| `firewall_policy.vlan_filter` | str | no | `"not specified"` | `[]` |
| `firewall_policy.voip_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.vpntunnel` | str | no | `"not specified"` | `[]` |
| `firewall_policy.waf_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.wanopt` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.wanopt_detection` | str | no | `"not specified"` | `["active","passive","off"]` |
| `firewall_policy.wanopt_passive_opt` | str | no | `"not specified"` | `["default","transparent","non-transparent"]` |
| `firewall_policy.wanopt_peer` | str | no | `"not specified"` | `[]` |
| `firewall_policy.wanopt_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.wccp` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.webcache` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.webcache_https` | str | no | `"not specified"` | `["disable","enable"]` |
| `firewall_policy.webfilter_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.webproxy_forward_server` | str | no | `"not specified"` | `[]` |
| `firewall_policy.webproxy_profile` | str | no | `"not specified"` | `[]` |
| `firewall_policy.wsso` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ztna_device_ownership` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ztna_ems_tag` | list | no | `"not specified"` | `[]` |
| `firewall_policy.ztna_ems_tag.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.ztna_ems_tag_negate` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ztna_ems_tag_secondary` | list | no | `"not specified"` | `[]` |
| `firewall_policy.ztna_ems_tag_secondary.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.ztna_geo_tag` | list | no | `"not specified"` | `[]` |
| `firewall_policy.ztna_geo_tag.name` | str | yes | `"not specified"` | `[]` |
| `firewall_policy.ztna_policy_redirect` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ztna_status` | str | no | `"not specified"` | `["enable","disable"]` |
| `firewall_policy.ztna_tags_match_logic` | str | no | `"not specified"` | `["or","and"]` |
| `member_path` | str | no | `"not specified"` | `[]` |
| `member_state` | str | no | `"not specified"` | `["present","absent"]` |
| `self` | str | no | `"not specified"` | `[]` |
| `state` | str | no | `"not specified"` | `["present","absent"]` |
| `vdom` | str | no | `"root"` | `[]` |
