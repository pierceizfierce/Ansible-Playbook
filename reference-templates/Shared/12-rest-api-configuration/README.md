# REST API configuration automation

Illustrative (not vendor-specific) API contract: GET/PATCH `/v1/interfaces/<id>` returns JSON description and strong ETag; server enforces If-Match and accepts JSON PATCH body as an object update. Verify vendor contract **before** any use. Render offline. Live requires change review, explicit endpoint, typed gates, scoped bearer token from ATLAS_API_TOKEN and certificate trust. No redirects; no raw body/token output. No automatic retries or rollback. Capture old description privately before change, handle HTTP 412 as stop, verify after; rollback only with reviewed fresh ETag and prior value. [Ansible URI module](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/uri_module.html).

See `MODULE-OPTIONS.md` and comment-only `module-options.yml` for the installed versionâ€™s module parameters.
